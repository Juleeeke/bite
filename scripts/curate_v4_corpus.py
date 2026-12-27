#!/usr/bin/env python3
"""Curate PRISMA-grade v4 literature pool (180-220 target bibliography + G4 device candidates).

Reads cached raw JSONL outputs from scripts/expand_literature_database.py plus existing SQLite
database records (preserving all existing paper_ids, samples, and measurements), performs:
  1) Normalized DOI + title/year deduplication
  2) Doc-type & relevance screening with explicit PRISMA exclusion reasons
  3) Publisher normalization & balance auditing (Elsevier, Wiley, ACS, RSC, Springer Nature, etc.)
  4) Gap-topic tagging (2023, 2008-2014 classics, foundational, competing reviews, G3/G4/G5,
     DFT/ML, n-type pairing, cost/recycling/sustainability)
  5) Balanced curation of 180-220 core references + G4 device-pairing candidate queue
  6) Non-destructive sync to data/processed/bst_thermoelectric.db + exported CSV/JSON reports
"""

from __future__ import annotations

import json
import re
import sqlite3
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from bst_review.config import load_search_config
from bst_review.literature.classifier import PaperClassifier
from bst_review.literature.clients import normalize_doi
from expand_literature_database import (
    INTERIM_V4_DIR,
    MAIN_REPO,
    RAW_CR_DIR,
    RAW_OA_DIR,
    _read_jsonl,
    normalize_publisher,
    parse_crossref_item,
    parse_openalex_item,
)

DB_PATH = ROOT / "data" / "processed" / "bst_thermoelectric.db"
CORE53_PATH = (
    MAIN_REPO
    / "gemini_track"
    / "07_nc_reconstruction_v3"
    / "03_reconstructed_database"
    / "v3_primary_master_53.csv"
)
MS_V3_PATH = (
    MAIN_REPO
    / "gemini_track"
    / "08_review_draft_zh"
    / "P型BiSbTe热电材料研究进展综述_期刊排版版.md"
)
PDF_DIR_MAIN = MAIN_REPO / "data" / "raw" / "pdfs"

# Explicit regex patterns for gap-topic tagging (case-insensitive)
GAP_PATTERNS: dict[str, re.Pattern[str]] = {
    "dft_ml": re.compile(
        r"\b(?:first-principles|first principles|density functional|dft|boltzmann|machine learning|"
        r"deep learning|neural network|high-throughput|formation energy|ab initio|phonon dispersion|"
        r"electronic structure calculation)\b",
        re.I,
    ),
    "ntype_pair": re.compile(
        r"(?:bi2te2\.7se0\.3|bi2te2\.8se0\.2|bi2te2\.5se0\.5|bi2te3-xsex|bi2\(te,se\)3|"
        r"n-type\s+bi2te3|counterpart|compatibility factor|p-n\s+pair|matched\s+n-type)",
        re.I,
    ),
    "cost_recycle": re.compile(
        r"\b(?:recycl\w*|sustainab\w*|life cycle|lca|scarcity|circular|tellurium supply|"
        r"raw material cost|economic\w*|cost-effective|techno-economic|critical material|"
        r"remanufactur\w*|urban mining|recovery of tellurium)\b",
        re.I,
    ),
    "device_g4": re.compile(
        r"(?:conversion efficiency|module efficiency|power generation efficiency|"
        r"maximum temperature difference|cooling temperature difference|Δt\s*max|dtmax|"
        r"unicouple|thermoelectric module|thermoelectric cooler|thermoelectric generator|"
        r"peltier cooler|microcooler|diffusion barrier|barrier layer|contact resistivity|"
        r"contact resistance|interfacial resistance|metallization|solder\w*|single-leg|multi-pair)",
        re.I,
    ),
    "aging_g5": re.compile(
        r"\b(?:thermal cycl\w*|long-term stability|aging|ageing|service life|reliability|"
        r"degradation|thermal shock|endurance|lifetime|stability test|isothermal)\b",
        re.I,
    ),
    "scale_mfg_g3": re.compile(
        r"\b(?:scalab\w*|batch\w*|reproducib\w*|uniformity|large-size|large size|large-scale|"
        r"industrial|mass production|commercial\w*|additive manufacturing|3d print\w*|"
        r"selective laser melting|slm|extrusion|hot forging|hot deformation|zone melting)\b",
        re.I,
    ),
    "mechanical_g3": re.compile(
        r"\b(?:flexural strength|bending strength|compressive strength|fracture toughness|"
        r"vickers hardness|machinability|mechanical propert\w*|mechanical robustness|plasticity|cleavage)\b",
        re.I,
    ),
    "melt_spin_defect": re.compile(
        r"\b(?:melt spinn\w*|melt-spinn\w*|melt spun|antisite|point defect|defect engineering|"
        r"te excess|excess te|liquid-phase|liquid phase|self-compensation|stoichiometr\w*)\b",
        re.I,
    ),
    "lorenz_anisotropy": re.compile(
        r"\b(?:lorenz|wiedemann-franz|anisotrop\w*|texture|lotgering|bipolar|weighted mobility|"
        r"measurement direction|parallel|perpendicular)\b",
        re.I,
    ),
    "competing_review": re.compile(
        r"\b(?:review|roadmap|perspective|overview|recent advances|progress in|state of the art)\b",
        re.I,
    ),
}

EFFICIENCY_VAL_RE = re.compile(
    r"(?:efficiency|η)\s*(?:of|up to|reaches|reached|≈|~|=|>|is)?\s*\d+(?:\.\d+)?\s*%",
    re.I,
)
DTMAX_VAL_RE = re.compile(
    r"(?:Δt\s*max|dt\s*max|maximum\s+temperature\s+difference|cooling\s+of|temperature\s+difference)\s*"
    r"(?:of|up to|reaches|reached|≈|~|=|>)?\s*\d{2}(?:\.\d+)?\s*k\b",
    re.I,
)
RHOC_VAL_RE = re.compile(
    r"(?:contact\s+resistivity|ρc|rho\s*c)\s*(?:of|below|<|≈|~|=|as low as)?\s*\d+(?:\.\d+)?\s*"
    r"(?:μω|µω|uohm|microohm)",
    re.I,
)
ZT_VAL_RE = re.compile(
    r"(?:zt|z\s*t)\s*(?:ave|avg|max|m)?\s*(?:of|up to|reaches|reached|≈|~|=|>)?\s*[012]\.\d{1,2}",
    re.I,
)

EXCLUDED_DOC_TYPES = {
    "peer-review",
    "erratum",
    "correction",
    "retraction",
    "editorial",
    "letter",
    "paratext",
    "dataset",
    "component",
    "grant",
    "posted-content",  # keep preprint separate unless flagged in core53
}

# Explicit DOIs for competing reviews named in 00_positioning_v4.md and docs/handoff.md
PRIORITY_REVIEW_DOIS = {
    "10.1021/acsami.2c13109",       # Shi et al. 2022 ACS AMI
    "10.1080/27660400.2025.2586299",# Kumari et al. 2025 STAM-M (benchmark study)
    "10.1002/cmt2.70009",           # Liu et al. 2025 CMT
    "10.1002/smsc.202400284",       # Zhuang, Yu & Li 2025 Small Sci.
    "10.1016/j.jpowsour.2025.237722",# JPS 2025 power gen review
    "10.1016/j.ccr.2026.218176",    # Bao et al. 2026 CCR flexible thin films
    "10.1016/j.mtelec.2026.100243", # Hu et al. 2026 MTE scalable mfg & microcooling
    "10.1002/aelm.201800904",       # Witting et al. 2019 Adv. Electron. Mater.
    "10.1093/nsr/nwaa259",          # Pei et al. 2020 NSR
    "10.1038/s41563-020-00852-w",   # Mao, Chen & Ren 2021 Nat. Mater.
    "10.1038/nmat2090",             # Snyder & Toberer 2008 Nat. Mater.
}

TITLE_BST_RE = re.compile(
    r"(?:bi\s*0?\.[23456]\s*sb\s*1?\.[45678]\s*te\s*3|bi\s*x\s*sb\s*2|bisbte|bi[-–]sb[-–]te|"
    r"\(\s*bi\s*,\s*sb\s*\)\s*2\s*te\s*3|bismuth\s+antimony\s+telluride|"
    r"bi\s*2\s*te\s*3\s*[-–/]\s*sb\s*2\s*te\s*3|sb\s*2\s*te\s*3\s*[-–/]\s*bi\s*2\s*te\s*3)",
    re.I,
)
TITLE_BI2TE3_RE = re.compile(
    r"(?:bi\s*2\s*te\s*3|bismuth\s+telluride|bi\s*2\s*\(\s*te\s*,\s*se\s*\)\s*3|bi[-–]te|"
    r"bi\s*0?\.[23456]\s*sb\s*1?\.[45678]\s*te\s*3|bisbte|bi[-–]sb[-–]te|\(\s*bi\s*,\s*sb\s*\)\s*2\s*te\s*3|"
    r"bismuth\s+antimony\s+telluride|sb\s*2\s*te\s*3)",
    re.I,
)
TITLE_NOISE_RE = re.compile(
    r"(?:zeolite|calcium cobaltite|ca3alsb3|ca4sb2o|mg2si\b|v2o5|polypyrrole|"
    r"tellurium nanorods|tellurium-free\s+thermoelectric\s+performance\s+of\s+y-doped|"
    r"snse\b|pbse\b|cu2se\b|ag2se\b|bi2se3\s+nanosheet|bi2s3)",
    re.I,
)
THESIS_DOI_RE = re.compile(r"(?:10\.32657/|10\.33915/|etd\.|\.s\d{3}$)", re.I)
DUPLICATE_REPRINT_DOIS = {
    "10.1088/0508-3443/5/12/513",   # 1954 correspondence duplicate of 5/11/303
    "10.1016/0042-207x(56)90348-7", # 1956 Vacuum abstract reprint of 69/2/310
    "10.1038/nature11645",          # 2012 Corrigendum to nature11439
}

HIGH_PRIORITY_PUBLISHERS = {"Elsevier", "Wiley"}


def _title_key(title: str, year: Any) -> str:
    t = re.sub(r"[^a-z0-9]", "", (title or "").lower())
    y = str(int(year)) if pd.notna(year) and str(year).replace(".0", "").isdigit() else ""
    return f"ty::{t[:100]}::{y}"


def _clean_str(val: Any) -> str:
    if val is None or (isinstance(val, float) and pd.isna(val)):
        return ""
    return str(val).strip()


def _safe_int(val: Any, default: int | None = None) -> int | None:
    try:
        if val is None or (isinstance(val, float) and pd.isna(val)):
            return default
        s = str(val).strip()
        if not s:
            return default
        return int(float(s))
    except Exception:
        return default


def load_all_raw_records() -> tuple[list[dict[str, Any]], dict[str, int]]:
    records: list[dict[str, Any]] = []
    source_counts: dict[str, int] = {}

    # 1. Existing DB records (v1 baseline only: paper_id <= 300, preserves idempotency across re-runs)
    with sqlite3.connect(DB_PATH) as con:
        df_db = pd.read_sql("SELECT * FROM papers WHERE paper_id <= 300", con)
    source_counts["existing_db_v1"] = len(df_db)
    for row in df_db.to_dict(orient="records"):
        doi = normalize_doi(row.get("doi"))
        records.append(
            {
                "doi": doi,
                "openalex_id": _clean_str(row.get("openalex_id")),
                "title": _clean_str(row.get("title")),
                "authors": _clean_str(row.get("authors")),
                "first_author": _clean_str(row.get("first_author")),
                "journal": _clean_str(row.get("journal")),
                "publisher": normalize_publisher("", _clean_str(row.get("journal")), doi),
                "pub_year": _safe_int(row.get("pub_year")),
                "pub_date": _clean_str(row.get("pub_date")),
                "volume": _clean_str(row.get("volume")),
                "issue": _clean_str(row.get("issue")),
                "pages": _clean_str(row.get("pages")),
                "abstract": _clean_str(row.get("abstract")),
                "cited_by_count": _safe_int(row.get("cited_by_count"), 0),
                "is_open_access": bool(row.get("is_open_access")),
                "oa_url": _clean_str(row.get("oa_url")),
                "doc_type": _clean_str(row.get("doc_type")),
                "source_api": "db_v1",
                "query_id": "db_v1",
                "existing_paper_id": _safe_int(row.get("paper_id")),
                "existing_curation_status": _clean_str(row.get("curation_status")),
                "existing_pdf_path": _clean_str(row.get("pdf_path")),
                "existing_notes_path": _clean_str(row.get("notes_path")),
            }
        )

    # 2. OpenAlex v4 raw JSONL
    oa_total = 0
    for p in sorted(RAW_OA_DIR.glob("*.jsonl")):
        qid = p.stem
        items = _read_jsonl(p)
        oa_total += len(items)
        source_counts[f"oa::{qid}"] = len(items)
        for it in items:
            records.append(parse_openalex_item(it, qid))
    source_counts["openalex_v4_total"] = oa_total

    # 3. Crossref v4 raw JSONL
    cr_total = 0
    for p in sorted(RAW_CR_DIR.glob("*.jsonl")):
        items = _read_jsonl(p)
        cr_total += len(items)
        source_counts[f"cr::{p.stem}"] = len(items)
        for it in items:
            qid = it.get("_query_id") or p.stem
            records.append(parse_crossref_item(it, qid))
    source_counts["crossref_v4_total"] = cr_total

    return records, source_counts


def merge_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    merged: dict[str, dict[str, Any]] = {}
    for rec in records:
        doi = normalize_doi(rec.get("doi"))
        rec = dict(rec)
        rec["doi"] = doi
        key = f"doi::{doi}" if doi else _title_key(rec.get("title", ""), rec.get("pub_year"))
        if key in ("", "ty::::"):
            continue

        if key not in merged:
            entry = dict(rec)
            entry["source_apis"] = rec.get("source_api", "")
            entry["matched_queries"] = rec.get("query_id", "")
            merged[key] = entry
        else:
            ex = merged[key]
            apis = set(filter(None, ex.get("source_apis", "").split(";")))
            if rec.get("source_api"):
                apis.add(rec["source_api"])
            ex["source_apis"] = ";".join(sorted(apis))

            qids = set(filter(None, ex.get("matched_queries", "").split(";")))
            if rec.get("query_id"):
                qids.add(rec["query_id"])
            ex["matched_queries"] = ";".join(sorted(qids))

            for f in (
                "openalex_id", "title", "authors", "first_author", "journal",
                "pub_date", "volume", "issue", "pages", "oa_url", "doc_type",
                "existing_paper_id", "existing_curation_status", "existing_pdf_path",
                "existing_notes_path",
            ):
                if not ex.get(f) and rec.get(f):
                    ex[f] = rec[f]

            # Prefer non-Unknown publisher
            if (not ex.get("publisher") or ex.get("publisher") == "Unknown") and rec.get("publisher") and rec.get("publisher") != "Unknown":
                ex["publisher"] = rec["publisher"]
            if ex.get("source_api") == "db_v1" and rec.get("publisher") and rec.get("publisher") != "Unknown":
                ex["publisher"] = rec["publisher"]

            if len(_clean_str(rec.get("abstract"))) > len(_clean_str(ex.get("abstract"))):
                ex["abstract"] = rec["abstract"]

            c_old = _safe_int(ex.get("cited_by_count"), 0) or 0
            c_new = _safe_int(rec.get("cited_by_count"), 0) or 0
            ex["cited_by_count"] = max(c_old, c_new)
            ex["is_open_access"] = bool(ex.get("is_open_access") or rec.get("is_open_access"))
            if ex.get("pub_year") is None and rec.get("pub_year") is not None:
                ex["pub_year"] = rec["pub_year"]

    return list(merged.values())


def load_reference_flags() -> tuple[set[str], set[str], set[str]]:
    core53_dois: set[str] = set()
    if CORE53_PATH.exists():
        df53 = pd.read_csv(CORE53_PATH)
        for d in df53["doi"].dropna():
            nd = normalize_doi(str(d))
            if nd:
                core53_dois.add(nd)

    ms_v3_dois: set[str] = set()
    if MS_V3_PATH.exists():
        txt = MS_V3_PATH.read_text(encoding="utf-8")
        idx = txt.find("## 参考文献")
        refs = txt[idx:] if idx != -1 else txt
        for raw_d in re.findall(r"10\.\d{4,9}/[^\s\)\]>\"']+", refs):
            nd = normalize_doi(raw_d)
            if nd:
                ms_v3_dois.add(nd)

    priority_file_dois: set[str] = set(PRIORITY_REVIEW_DOIS)
    pfile = ROOT / "configs" / "priority_dois.txt"
    if pfile.exists():
        for line in pfile.read_text(encoding="utf-8").splitlines():
            nd = normalize_doi(line)
            if nd:
                priority_file_dois.add(nd)

    return core53_dois, ms_v3_dois, priority_file_dois


def tag_gap_topics(title: str, abstract: str, doc_type: str, matched_queries: str) -> list[str]:
    text = f"{title} {abstract}"
    tags: list[str] = []
    for name, pat in GAP_PATTERNS.items():
        if name == "competing_review":
            if pat.search(title) or doc_type == "review":
                tags.append(name)
        elif pat.search(text):
            tags.append(name)
    if "S5_gap_dft_ml" in matched_queries and "dft_ml" not in tags:
        tags.append("dft_ml")
    if "S6_gap_ntype_pair" in matched_queries and "ntype_pair" not in tags:
        tags.append("ntype_pair")
    if ("S8a_" in matched_queries or "S8b_" in matched_queries) and "cost_recycle" not in tags:
        tags.append("cost_recycle")
    if ("S3_device_module" in matched_queries) and "device_g4" not in tags:
        tags.append("device_g4")
    return sorted(set(tags))


def compute_device_score(title: str, abstract: str, is_bst_or_bi2te3: bool, year: int | None, cites: int) -> tuple[int, dict[str, bool]]:
    txt = f"{title} {abstract}"
    sig_eta = bool(EFFICIENCY_VAL_RE.search(txt))
    sig_dt = bool(DTMAX_VAL_RE.search(txt))
    sig_rhoc = bool(RHOC_VAL_RE.search(txt))
    sig_zt = bool(ZT_VAL_RE.search(txt))
    sig_module = bool(re.search(r"\b(?:module|unicouple|multi-pair|single-leg|cooler|tec|teg|microcooler|generator)\b", txt, re.I))
    sig_barrier = bool(re.search(r"\b(?:barrier layer|diffusion barrier|contact resistivity|interfacial|metallization)\b", txt, re.I))
    sig_cycling = bool(re.search(r"\b(?:thermal cycl\w*|aging|ageing|stability|reliability|hours|cycles)\b", txt, re.I))

    score = 0
    if is_bst_or_bi2te3:
        score += 10
    if sig_module:
        score += 15
    if sig_eta:
        score += 30
    if sig_dt:
        score += 25
    if sig_zt:
        score += 20
    if sig_rhoc:
        score += 15
    if sig_barrier:
        score += 10
    if sig_cycling:
        score += 10
    if year and year >= 2018:
        score += 5
    if cites >= 30:
        score += 5
    return score, {
        "has_eta_pct": sig_eta,
        "has_dtmax_k": sig_dt,
        "has_rhoc": sig_rhoc,
        "has_zt_mention": sig_zt,
        "has_module_kw": sig_module,
        "has_barrier_kw": sig_barrier,
        "has_cycling_kw": sig_cycling,
    }


def screen_record(
    rec: dict[str, Any],
    clf: PaperClassifier,
    core53_dois: set[str],
    ms_v3_dois: set[str],
    priority_dois: set[str],
) -> dict[str, Any]:
    doi = rec.get("doi") or ""
    title = _clean_str(rec.get("title"))
    abstract = _clean_str(rec.get("abstract"))
    doc_type = _clean_str(rec.get("doc_type")).lower()
    year = _safe_int(rec.get("pub_year"))
    cites = _safe_int(rec.get("cited_by_count"), 0) or 0
    mq = _clean_str(rec.get("matched_queries"))
    publisher = normalize_publisher(rec.get("publisher"), rec.get("journal"), doi)
    rec["publisher"] = publisher

    # Classify using existing project classifier
    c = clf.classify(rec)
    c["publisher"] = publisher
    c["in_db_v1"] = bool(rec.get("existing_paper_id"))
    c["in_core53"] = doi in core53_dois
    c["in_manuscript_v3"] = doi in ms_v3_dois
    c["is_priority_review_or_seed"] = doi in priority_dois
    c["has_local_pdf"] = bool(rec.get("existing_pdf_path"))

    combined = f"{title} {abstract}".lower()
    is_bi2te3_family = bool(
        re.search(r"bi\s*2\s*te\s*3|bismuth\s+telluride|bismuth\s+antimony\s+telluride|bisbte|bi-sb-te|\(bi,sb\)2te3|bi0?\.\d*sb", combined)
    )
    is_bst_exact = bool(
        re.search(r"bisbte|bi-sb-te|bi–sb–te|\(bi,sb\)2te3|bismuth\s+antimony\s+telluride|bi\s*0?\.[23456]\s*sb\s*1?\.[45678]\s*te\s*3|bi\s*x\s*sb\s*2", combined)
    )
    is_te_kw = bool(re.search(r"thermoelectric|seebeck|peltier|figure of merit|\bzt\b|power factor|thermal conductivity", combined))

    gap_tags = tag_gap_topics(title, abstract, doc_type, mq)
    c["gap_topics"] = ";".join(gap_tags)

    dev_score, dev_sigs = compute_device_score(title, abstract, is_bi2te3_family, year, cites)
    c["device_candidate_score"] = dev_score
    for k, v in dev_sigs.items():
        c[k] = v

    # PRISMA Screening Decision
    # Always retain core53, manuscript_v3 refs, priority reviews, and verified foundational seeds
    is_peer_review_or_erratum = (
        doc_type in ("peer-review", "erratum", "correction", "retraction", "editorial", "paratext", "dataset", "component")
        or doi in DUPLICATE_REPRINT_DOIS
        or bool(re.search(r"\.s\d{3}$", doi))
        or bool(re.match(r"^(?:review for|author response for|decision letter for|correction[: ]|erratum|corrigendum|retraction)", title.lower()))
    )
    is_foundational_seed = any(
        s in mq
        for s in (
            "Goldsmid_1954", "Goldsmid_1958", "Venkatasubramanian_2001",
            "Tang_2007", "Dresselhaus_2007", "Ma_2008", "Xie_2010",
            "Hu_2014", "Gaultois_2013", "Biswas_2012",
        )
    ) and not is_peer_review_or_erratum
    must_keep = c["in_core53"] or c["in_manuscript_v3"] or c["is_priority_review_or_seed"] or is_foundational_seed

    if is_peer_review_or_erratum and not must_keep:
        prisma_status = "excluded"
        excl_reason = f"non_research_doc_type:{doc_type or 'review_correspondence'}"
    elif not doi:
        prisma_status = "excluded"
        excl_reason = "missing_doi"
    elif must_keep:
        prisma_status = "included_pool"
        excl_reason = ""
    elif not is_te_kw:
        prisma_status = "excluded"
        excl_reason = "non_thermoelectric_topic"
    elif not is_bi2te3_family and not ("cost_recycle" in gap_tags and "tellurium" in combined):
        prisma_status = "excluded"
        excl_reason = "wrong_material_system"
    elif not is_bst_exact and not any(g in gap_tags for g in ("device_g4", "ntype_pair", "cost_recycle", "competing_review", "aging_g5", "mechanical_g3", "scale_mfg_g3")):
        prisma_status = "excluded"
        excl_reason = "not_bst_or_v4_gap_topic"
    elif doc_type == "preprint":
        prisma_status = "excluded"
        excl_reason = "preprint_not_core"
    else:
        prisma_status = "included_pool"
        excl_reason = ""

    # Track thin-film-only flag separately (useful for PRISMA bulk-scope filtering)
    c["is_thin_film_only"] = (c["material_form_primary"] == "thin_film") and not c["in_core53"]
    c["prisma_status"] = prisma_status
    c["exclusion_reason"] = excl_reason
    return c


def select_curated_bibliography(df: pd.DataFrame, target_max: int = 218) -> tuple[pd.DataFrame, dict[str, int]]:
    """Select balanced 180-220 curated core references across every v4 priority bucket."""
    pool = df[df["prisma_status"] == "included_pool"].copy()
    # Clean helper flags for high-precision title matching
    pool["_t"] = pool["title"].fillna("").astype(str)
    pool["_tl"] = pool["_t"].str.lower()
    pool["_is_title_bst"] = pool["_t"].apply(lambda s: bool(TITLE_BST_RE.search(s)))
    pool["_is_title_bi2te3"] = pool["_t"].apply(lambda s: bool(TITLE_BI2TE3_RE.search(s)))
    pool["_is_noise"] = pool["_t"].apply(lambda s: bool(TITLE_NOISE_RE.search(s))) | pool["doi"].fillna("").apply(lambda s: bool(THESIS_DOI_RE.search(s)))
    pool["_is_cyrillic"] = pool["_t"].apply(lambda s: bool(re.search(r"[А-Яа-яЁё]", s)))
    pool["_is_ntype_only"] = pool["_tl"].str.contains("n-type|n‐type") & ~pool["_tl"].str.contains("p-type|p‐type|module|unicouple|bisbte|bi-sb-te|bi0\\.5|bi0\\.4")

    selected: dict[str, str] = {}  # doi -> bucket

    def _pick(subset: pd.DataFrame, bucket: str, limit: int | None = None, sort_cols: list[str] | None = None, asc: list[bool] | None = None) -> int:
        sub = subset[~subset["doi"].isin(selected.keys())].copy()
        if sort_cols:
            sub = sub.sort_values(sort_cols, ascending=asc or [False] * len(sort_cols), na_position="last")
        if limit is not None:
            sub = sub.head(limit)
        for d in sub["doi"].tolist():
            selected[d] = bucket
        return len(sub)

    bucket_counts: dict[str, int] = {}

    # 1. Core 53 paired primary studies (mandatory anchor!)
    bucket_counts["A_core53_primary"] = _pick(pool[pool["in_core53"]], "A_core53_primary")

    # 2. Priority competing reviews & benchmark studies + top recent Bi2Te3/BST reviews
    bucket_counts["B_competing_reviews"] = _pick(
        pool[pool["is_priority_review_or_seed"]],
        "B_competing_reviews",
    )
    extra_revs = pool[
        (pool["gap_topics"].str.contains("competing_review", na=False))
        & (pool["pub_year"].fillna(0) >= 2018)
        & (pool["doc_type"].isin(["review", "article", "journal-article"]))
        & (~pool["is_thin_film_only"])
        & (~pool["_is_noise"])
        & (pool["_is_title_bi2te3"])
    ]
    bucket_counts["B_competing_reviews"] += _pick(
        extra_revs, "B_competing_reviews", limit=7, sort_cols=["cited_by_count"], asc=[False]
    )

    # 3. Foundational classics (pre-2008: verified seed classics + BST/Bi2Te3 landmark papers)
    found_seeds = pool[
        pool["matched_queries"].fillna("").str.contains("Goldsmid_|Venkatasubramanian_|Tang_2007|Dresselhaus_2007", regex=True)
        & (pool["pub_year"].fillna(9999) <= 2007)
    ]
    bucket_counts["C_foundational_pre2008"] = _pick(found_seeds, "C_foundational_pre2008", limit=6, sort_cols=["pub_year"], asc=[True])
    found_pre2008 = pool[
        (pool["pub_year"].fillna(9999) <= 2007)
        & (pool["pub_year"].fillna(0) >= 1950)
        & (pool["_is_title_bst"] | (pool["_is_title_bi2te3"] & ~pool["is_thin_film_only"]))
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
    ]
    bucket_counts["C_foundational_pre2008"] += _pick(
        found_pre2008, "C_foundational_pre2008", limit=max(0, 10 - bucket_counts["C_foundational_pre2008"]), sort_cols=["cited_by_count"], asc=[False]
    )

    # 4. 2008-2014 melt-spinning & point-defect classics (strictly BST in title + verified seeds)
    ms_seeds = pool[
        pool["matched_queries"].fillna("").str.contains("Ma_2008|Xie_2009|Xie_2010|Hu_2014|Biswas_2012|Gaultois_2013", regex=True)
        & (pool["pub_year"].fillna(0).between(2008, 2014))
    ]
    bucket_counts["D_classics_2008_2014"] = _pick(ms_seeds, "D_classics_2008_2014", limit=6, sort_cols=["cited_by_count"], asc=[False])
    ms_2008_2014 = pool[
        (pool["pub_year"].fillna(0).between(2008, 2014))
        & (~pool["is_thin_film_only"])
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
        & (~pool["_is_ntype_only"])
        & (pool["_is_title_bst"])
    ]
    bucket_counts["D_classics_2008_2014"] += _pick(
        ms_2008_2014, "D_classics_2008_2014", limit=max(0, 16 - bucket_counts["D_classics_2008_2014"]), sort_cols=["cited_by_count"], asc=[False]
    )

    # 5. Fill glaring 2023 gap (manuscript v3 only had 2! Prefer English BST & module/barrier articles)
    y2023 = pool[
        (pool["pub_year"] == 2023)
        & (~pool["is_thin_film_only"])
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
        & (pool["_is_title_bst"] | (pool["_is_title_bi2te3"] & pool["gap_topics"].str.contains("device_g4|aging_g5|mechanical_g3", na=False)))
        & (pool["doc_type"].isin(["article", "journal-article", "review"]))
    ]
    bucket_counts["E_2023_supplement"] = _pick(
        y2023,
        "E_2023_supplement",
        limit=18,
        sort_cols=["_is_title_bst", "cited_by_count"],
        asc=[False, False],
    )

    # 6. G4 Device/module efficiency & cooling pairing candidates (must be BST/Bi2Te3 in title!)
    dev_cands = pool[
        (pool["device_candidate_score"] >= 50)
        & (~pool["is_thin_film_only"])
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
        & (pool["_is_title_bi2te3"])
        & (pool["pub_year"].fillna(0) >= 2016)
    ]
    bucket_counts["F_device_module_G4_G5"] = _pick(
        dev_cands,
        "F_device_module_G4_G5",
        limit=24,
        sort_cols=["_is_title_bst", "device_candidate_score", "cited_by_count"],
        asc=[False, False, False],
    )

    # 7. G3 Scalable manufacturing, batch repeatability, mechanical & G5 aging
    g3_g5 = pool[
        (pool["gap_topics"].str.contains("scale_mfg_g3|aging_g5|mechanical_g3", na=False))
        & (~pool["is_thin_film_only"])
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
        & (pool["_is_title_bst"] | (pool["_is_title_bi2te3"] & pool["gap_topics"].str.contains("mechanical_g3|aging_g5", na=False)))
        & (pool["pub_year"].fillna(0) >= 2018)
    ]
    bucket_counts["G_scale_mfg_mech_G3_G5"] = _pick(
        g3_g5, "G_scale_mfg_mech_G3_G5", limit=14, sort_cols=["_is_title_bst", "cited_by_count"], asc=[False, False]
    )

    # 8. Gap topic: DFT / first-principles / ML (strictly Bi2Te3/BST/Sb2Te3 in title + computational/defect/ML kw)
    dft_title_kw = re.compile(r"first-principles|first principles|density functional|\bdft\b|ab initio|boltzmann|machine learning|neural network|predict|high-throughput|formation energy|band structure|defect|electronic origin|phonon", re.I)
    dft_ml = pool[
        (pool["gap_topics"].str.contains("dft_ml", na=False))
        & (~pool["is_thin_film_only"])
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
        & (pool["_is_title_bi2te3"])
        & (pool["_t"].apply(lambda s: bool(dft_title_kw.search(s))))
    ]
    bucket_counts["H_gap_dft_ml"] = _pick(
        dft_ml, "H_gap_dft_ml", limit=10, sort_cols=["_is_title_bst", "cited_by_count"], asc=[False, False]
    )

    # 9. Gap topic: n-type counterpart pairing (strictly Bi2Te3/Bi2(Te,Se)3/BST module in title)
    ntype = pool[
        (pool["gap_topics"].str.contains("ntype_pair", na=False))
        & (~pool["is_thin_film_only"])
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
        & (pool["_is_title_bi2te3"])
        & (pool["pub_year"].fillna(0) >= 2016)
    ]
    bucket_counts["I_gap_ntype_pair"] = _pick(
        ntype, "I_gap_ntype_pair", limit=8, sort_cols=["device_candidate_score", "cited_by_count"], asc=[False, False]
    )

    # 10. Gap topic: cost, Te scarcity, sustainability & recycling (title must mention recycle/scrap/waste/scarcity/cost/sustainab/te-free + TE/Bi2Te3/BST)
    cost_title_kw = re.compile(r"recycl|sustainab|life cycle|scarcity|circular|recovery|scrap|tellurium-free|cost|waste", re.I)
    cost_rec = pool[
        (pool["gap_topics"].str.contains("cost_recycle", na=False))
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
        & (pool["_t"].apply(lambda s: bool(cost_title_kw.search(s))))
        & (pool["_is_title_bi2te3"] | pool["_tl"].str.contains("thermoelectric"))
        & (~pool["_tl"].str.contains("flexible|stretchable|fabric|thin film"))
    ]
    bucket_counts["J_gap_cost_recycle"] = _pick(
        cost_rec, "J_gap_cost_recycle", limit=10, sort_cols=["_is_title_bi2te3", "cited_by_count"], asc=[False, False]
    )

    # 11. Balance Elsevier & Wiley key BST papers (2015-2026, strictly BST in title!)
    ew_pool = pool[
        (pool["publisher"].isin(HIGH_PRIORITY_PUBLISHERS))
        & (~pool["is_thin_film_only"])
        & (~pool["_is_noise"])
        & (~pool["_is_cyrillic"])
        & (pool["pub_year"].fillna(0) >= 2015)
        & (pool["_is_title_bst"])
    ]
    remaining_budget = max(0, target_max - len(selected))
    bucket_counts["K_elsevier_wiley_key"] = _pick(
        ew_pool, "K_elsevier_wiley_key", limit=min(24, remaining_budget), sort_cols=["cited_by_count"], asc=[False]
    )

    # 12. Retain remaining verified manuscript v3 refs up to target_max
    remaining_budget = max(0, target_max - len(selected))
    if remaining_budget > 0:
        ms_rem = pool[pool["in_manuscript_v3"] & (~pool["is_thin_film_only"])]
        bucket_counts["L_manuscript_v3_retained"] = _pick(
            ms_rem, "L_manuscript_v3_retained", limit=remaining_budget, sort_cols=["cited_by_count"], asc=[False]
        )
    else:
        bucket_counts["L_manuscript_v3_retained"] = 0

    df_out = df.copy()
    df_out["in_v4_curated"] = df_out["doi"].isin(selected.keys())
    df_out["v4_bucket"] = df_out["doi"].map(selected).fillna("")
    return df_out, bucket_counts


def sync_to_sqlite(df_all: pd.DataFrame, df_dev: pd.DataFrame) -> dict[str, int]:
    """Non-destructively sync curated & included_pool papers into SQLite DB preserving all existing paper_ids."""
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with sqlite3.connect(DB_PATH) as con:
        con.execute("PRAGMA foreign_keys = ON;")

        # Existing DOI -> paper_id map
        existing_map = {
            (normalize_doi(d) or ""): pid
            for pid, d in con.execute("SELECT paper_id, doi FROM papers").fetchall()
        }

        # Insert new papers from included_pool (curated + high-relevance BST pool) so DB is rich & queryable
        to_insert = df_all[
            (df_all["prisma_status"] == "included_pool")
            & (df_all["doi"].notna())
            & (~df_all["doi"].isin(existing_map.keys()))
        ].copy()

        inserted_count = 0
        for row in to_insert.to_dict(orient="records"):
            doi = row["doi"]
            # Check era constraint ('recent_2021_2026', 'foundational_classic', 'historical_other')
            era = row.get("era_category")
            if era not in ("recent_2021_2026", "foundational_classic", "historical_other"):
                y = _safe_int(row.get("pub_year"))
                era = "recent_2021_2026" if (y and y >= 2021) else "historical_other"
            mf = row.get("material_form_primary")
            if mf not in ("bulk", "thin_film", "composite", "device_or_flexible", "review", "unclassified"):
                mf = "unclassified"
            cur = con.execute(
                """
                INSERT OR IGNORE INTO papers (
                    doi, openalex_id, title, authors, first_author, journal,
                    pub_year, pub_date, volume, issue, pages, abstract,
                    cited_by_count, is_open_access, oa_url, doc_type,
                    source_apis, matched_queries, era_category, material_form_primary,
                    modification_tags, relevance_score, curation_status,
                    retrieved_at, created_at, updated_at
                ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
                """,
                (
                    doi,
                    _clean_str(row.get("openalex_id")),
                    _clean_str(row.get("title")),
                    _clean_str(row.get("authors")),
                    _clean_str(row.get("first_author")),
                    _clean_str(row.get("journal")),
                    _safe_int(row.get("pub_year")),
                    _clean_str(row.get("pub_date")),
                    _clean_str(row.get("volume")),
                    _clean_str(row.get("issue")),
                    _clean_str(row.get("pages")),
                    _clean_str(row.get("abstract")),
                    _safe_int(row.get("cited_by_count")),
                    1 if row.get("is_open_access") else 0,
                    _clean_str(row.get("oa_url")),
                    _clean_str(row.get("doc_type")),
                    _clean_str(row.get("source_apis")),
                    _clean_str(row.get("matched_queries")),
                    era,
                    mf,
                    _clean_str(row.get("modification_tags")),
                    float(row["relevance_score"]) if pd.notna(row.get("relevance_score")) else 0.0,
                    "metadata_only",
                    now_iso,
                    now_iso,
                    now_iso,
                ),
            )
            if cur.rowcount:
                inserted_count += 1

        # Refresh DOI -> paper_id map
        id_map = {
            (normalize_doi(d) or ""): pid
            for pid, d in con.execute("SELECT paper_id, doi FROM papers").fetchall()
        }

        # Flag the 8 peer-review reports + 1 erratum as excluded ONLY if they have 0 linked samples
        excluded_v1 = 0
        for pid, d, dt, cur_stat in con.execute(
            "SELECT paper_id, doi, doc_type, curation_status FROM papers WHERE doc_type IN ('peer-review', 'erratum')"
        ).fetchall():
            n_samp = con.execute("SELECT COUNT(*) FROM samples WHERE paper_id = ?", (pid,)).fetchone()[0]
            if n_samp == 0 and cur_stat != "excluded":
                con.execute(
                    "UPDATE papers SET curation_status = 'excluded', updated_at = ? WHERE paper_id = ?",
                    (now_iso, pid),
                )
                con.execute(
                    "INSERT INTO review_audit_log (entity_type, entity_id, previous_status, new_status, reviewer, comment) VALUES (?,?,?,?,?,?)",
                    ("paper", str(pid), cur_stat, "excluded", "v4_prisma_pipeline", f"PRISMA non-research doc_type={dt}"),
                )
                excluded_v1 += 1

        # Create/replace v4 metadata sidecar table (keeps original papers schema 100% compatible)
        con.execute("DROP TABLE IF EXISTS v4_corpus_metadata;")
        con.execute(
            """
            CREATE TABLE v4_corpus_metadata (
                doi TEXT PRIMARY KEY,
                paper_id INTEGER,
                publisher TEXT,
                prisma_status TEXT,
                exclusion_reason TEXT,
                in_v4_curated INTEGER,
                v4_bucket TEXT,
                gap_topics TEXT,
                in_db_v1 INTEGER,
                in_core53 INTEGER,
                in_manuscript_v3 INTEGER,
                is_thin_film_only INTEGER,
                device_candidate_score INTEGER,
                updated_at TEXT
            );
            """
        )
        meta_rows = [
            (
                r["doi"],
                id_map.get(r["doi"]),
                _clean_str(r.get("publisher")),
                _clean_str(r.get("prisma_status")),
                _clean_str(r.get("exclusion_reason")),
                1 if r.get("in_v4_curated") else 0,
                _clean_str(r.get("v4_bucket")),
                _clean_str(r.get("gap_topics")),
                1 if r.get("in_db_v1") else 0,
                1 if r.get("in_core53") else 0,
                1 if r.get("in_manuscript_v3") else 0,
                1 if r.get("is_thin_film_only") else 0,
                int(_safe_int(r.get("device_candidate_score"), 0) or 0),
                now_iso,
            )
            for r in df_all[df_all["doi"].notna()].to_dict(orient="records")
        ]
        con.executemany(
            "INSERT OR REPLACE INTO v4_corpus_metadata VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            meta_rows,
        )

        # Create/replace v4 device pairing candidates table
        con.execute("DROP TABLE IF EXISTS v4_device_pairing_candidates;")
        con.execute(
            """
            CREATE TABLE v4_device_pairing_candidates (
                rank INTEGER PRIMARY KEY,
                doi TEXT UNIQUE,
                paper_id INTEGER,
                first_author TEXT,
                pub_year INTEGER,
                journal TEXT,
                publisher TEXT,
                title TEXT,
                cited_by_count INTEGER,
                device_candidate_score INTEGER,
                has_eta_pct INTEGER,
                has_dtmax_k INTEGER,
                has_rhoc INTEGER,
                has_zt_mention INTEGER,
                has_barrier_kw INTEGER,
                has_cycling_kw INTEGER,
                is_open_access INTEGER,
                oa_url TEXT,
                in_core53 INTEGER,
                has_local_pdf INTEGER,
                extraction_status TEXT DEFAULT 'pending_fulltext'
            );
            """
        )
        dev_rows = [
            (
                idx + 1,
                r["doi"],
                id_map.get(r["doi"]),
                _clean_str(r.get("first_author")),
                _safe_int(r.get("pub_year")),
                _clean_str(r.get("journal")),
                _clean_str(r.get("publisher")),
                _clean_str(r.get("title")),
                _safe_int(r.get("cited_by_count"), 0),
                int(_safe_int(r.get("device_candidate_score"), 0) or 0),
                1 if r.get("has_eta_pct") else 0,
                1 if r.get("has_dtmax_k") else 0,
                1 if r.get("has_rhoc") else 0,
                1 if r.get("has_zt_mention") else 0,
                1 if r.get("has_barrier_kw") else 0,
                1 if r.get("has_cycling_kw") else 0,
                1 if r.get("is_open_access") else 0,
                _clean_str(r.get("oa_url")),
                1 if r.get("in_core53") else 0,
                1 if r.get("has_local_pdf") else 0,
                "pending_fulltext",
            )
            for idx, r in enumerate(df_dev.to_dict(orient="records"))
        ]
        con.executemany(
            "INSERT OR REPLACE INTO v4_device_pairing_candidates VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            dev_rows,
        )

        con.commit()

        total_papers = con.execute("SELECT COUNT(*) FROM papers").fetchone()[0]
        total_samples = con.execute("SELECT COUNT(*) FROM samples").fetchone()[0]
        total_meas = con.execute("SELECT COUNT(*) FROM measurements").fetchone()[0]

        # Re-export data/processed/papers.csv
        pd.read_sql("SELECT * FROM papers ORDER BY paper_id", con).to_csv(
            ROOT / "data" / "processed" / "papers.csv", index=False
        )

    return {
        "inserted_new_papers": inserted_count,
        "excluded_v1_non_research": excluded_v1,
        "db_total_papers": total_papers,
        "db_total_samples_preserved": total_samples,
        "db_total_measurements_preserved": total_meas,
    }


def main() -> None:
    INTERIM_V4_DIR.mkdir(parents=True, exist_ok=True)
    cfg = load_search_config()
    clf = PaperClassifier(cfg)
    core53_dois, ms_v3_dois, priority_dois = load_reference_flags()

    print("=== Loading all raw records ===")
    raw_records, source_counts = load_all_raw_records()
    print(f"Total raw records loaded: {len(raw_records)}")

    print("=== Deduplicating & merging ===")
    merged = merge_records(raw_records)
    dup_removed = len(raw_records) - len(merged)
    print(f"Unique merged records: {len(merged)} (duplicates removed: {dup_removed})")

    print("=== Screening & tagging ===")
    screened = [screen_record(r, clf, core53_dois, ms_v3_dois, priority_dois) for r in merged]
    df = pd.DataFrame(screened)

    # Sort deterministically
    df = df.sort_values(
        by=["prisma_status", "in_core53", "is_priority_review_or_seed", "device_candidate_score", "cited_by_count"],
        ascending=[False, False, False, False, False],
        na_position="last",
    ).reset_index(drop=True)

    print("=== Curating balanced 180-220 bibliography ===")
    df, bucket_counts = select_curated_bibliography(df, target_max=218)

    # Device pairing candidate queue (top 60 non-thin-film strictly BST/Bi2Te3 in title with device signals)
    dev_pool = df[
        (df["prisma_status"] == "included_pool")
        & (~df["is_thin_film_only"])
        & (df["title"].fillna("").apply(lambda s: bool(TITLE_BI2TE3_RE.search(s))))
        & (~df["title"].fillna("").apply(lambda s: bool(TITLE_NOISE_RE.search(s))))
        & (~df["doi"].fillna("").apply(lambda s: bool(THESIS_DOI_RE.search(s))))
        & (df["device_candidate_score"] >= 35)
        & (df["has_eta_pct"] | df["has_dtmax_k"] | df["has_rhoc"] | df["has_module_kw"])
    ].copy()
    dev_pool["_is_title_bst"] = dev_pool["title"].fillna("").apply(lambda s: bool(TITLE_BST_RE.search(s)))
    dev_pool = dev_pool.sort_values(
        by=["has_eta_pct", "has_dtmax_k", "has_zt_mention", "_is_title_bst", "device_candidate_score", "cited_by_count"],
        ascending=[False, False, False, False, False, False],
    ).head(60).drop(columns=["_is_title_bst"])

    # Save CSV outputs
    df.to_csv(INTERIM_V4_DIR / "prisma_screening_log.csv", index=False)
    curated_df = df[df["in_v4_curated"]].copy()
    curated_df.to_csv(INTERIM_V4_DIR / "v4_curated_bibliography.csv", index=False)
    dev_pool.to_csv(INTERIM_V4_DIR / "v4_device_pairing_candidates.csv", index=False)

    # Compute PRISMA & balance stats
    incl_df = df[df["prisma_status"] == "included_pool"]
    bulk_incl = incl_df[~incl_df["is_thin_film_only"]]
    excl_df = df[df["prisma_status"] == "excluded"]

    pub_comparison = {
        "db_v1": df[df["in_db_v1"]]["publisher"].value_counts().head(12).to_dict(),
        "core53": df[df["in_core53"]]["publisher"].value_counts().to_dict(),
        "included_pool_bulk": bulk_incl["publisher"].value_counts().head(12).to_dict(),
        "v4_curated_218": curated_df["publisher"].value_counts().head(15).to_dict(),
    }
    year_comparison = {
        "ms_v3_in_pool": df[df["in_manuscript_v3"]]["pub_year"].value_counts().sort_index().to_dict(),
        "v4_curated_218": curated_df["pub_year"].value_counts().sort_index().to_dict(),
        "included_pool_bulk_2020_2026": (
            bulk_incl[bulk_incl["pub_year"].fillna(0) >= 2020]["pub_year"].value_counts().sort_index().to_dict()
        ),
    }
    # Ensure JSON-serializable int keys
    year_comparison = {
        k: {str(int(yk)): int(yv) for yk, yv in v.items() if pd.notna(yk)}
        for k, v in year_comparison.items()
    }

    gap_counts_curated = Counter()
    for s in curated_df["gap_topics"].dropna():
        for tag in str(s).split(";"):
            if tag:
                gap_counts_curated[tag] += 1

    print("=== Syncing non-destructively to SQLite ===")
    db_sync = sync_to_sqlite(df, dev_pool)

    # Missing checks
    ms_v3_found = int(df["in_manuscript_v3"].sum())
    core53_found = int(df["in_core53"].sum())
    competing_found = {
        d: bool((df["doi"] == d).any())
        for d in sorted(PRIORITY_REVIEW_DOIS)
    }

    summary = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "prisma_flow": {
            "identified_raw_total": len(raw_records),
            "source_breakdown": source_counts,
            "duplicates_removed": dup_removed,
            "records_screened_unique": len(df),
            "excluded_total": len(excl_df),
            "excluded_by_reason": excl_df["exclusion_reason"].value_counts().to_dict(),
            "included_pool_total": len(incl_df),
            "included_pool_thin_film_only": int(incl_df["is_thin_film_only"].sum()),
            "included_pool_bulk_composite_device_review": len(bulk_incl),
            "v4_curated_bibliography_total": len(curated_df),
            "v4_curated_buckets": bucket_counts,
            "v4_curated_open_access_count": int(curated_df["is_open_access"].sum()),
            "v4_curated_has_local_pdf_count": int(curated_df["has_local_pdf"].sum()),
            "v4_device_candidates_exported": len(dev_pool),
        },
        "coverage_checks": {
            "core53_found": f"{core53_found}/{len(core53_dois)}",
            "manuscript_v3_dois_found": f"{ms_v3_found}/{len(ms_v3_dois)}",
            "priority_reviews_found": competing_found,
            "curated_2023_count": int((curated_df["pub_year"] == 2023).sum()),
            "curated_2008_2014_count": int(curated_df["pub_year"].fillna(0).between(2008, 2014).sum()),
            "curated_pre2008_count": int(curated_df["pub_year"].fillna(9999).le(2007).sum()),
        },
        "publisher_balance": pub_comparison,
        "year_distribution": year_comparison,
        "gap_topic_counts_in_curated": dict(gap_counts_curated.most_common()),
        "db_sync": db_sync,
    }
    (INTERIM_V4_DIR / "prisma_flow_summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("\n=== DONE CURATION ===")
    print(json.dumps({
        "identified_raw_total": summary["prisma_flow"]["identified_raw_total"],
        "duplicates_removed": summary["prisma_flow"]["duplicates_removed"],
        "records_screened_unique": summary["prisma_flow"]["records_screened_unique"],
        "included_pool_total": summary["prisma_flow"]["included_pool_total"],
        "v4_curated_total": summary["prisma_flow"]["v4_curated_bibliography_total"],
        "v4_curated_buckets": summary["prisma_flow"]["v4_curated_buckets"],
        "curated_2023": summary["coverage_checks"]["curated_2023_count"],
        "curated_2008_2014": summary["coverage_checks"]["curated_2008_2014_count"],
        "curated_pre2008": summary["coverage_checks"]["curated_pre2008_count"],
        "db_sync": summary["db_sync"],
    }, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
