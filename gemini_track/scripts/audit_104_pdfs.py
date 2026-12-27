#!/usr/bin/env python3
"""Independent full-text audit of all local PDFs for the Gemini review track.

Reads data/processed/bst_thermoelectric.db and data/raw/pdfs/*.pdf strictly read-only,
extracts verifiable text-level physical/metrological signals from every PDF, and writes:
  - gemini_track/02_corpus_selection/fulltext_104_audit.csv
  - gemini_track/03_data_and_audit/fulltext_audit_stats.json
"""

from __future__ import annotations

import csv
import json
import re
import sqlite3
from collections import Counter
from pathlib import Path
from typing import Any

import pymupdf

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DB_PATH = PROJECT_ROOT / "data" / "processed" / "bst_thermoelectric.db"
TRACK_ROOT = PROJECT_ROOT / "gemini_track"
AUDIT_CSV = TRACK_ROOT / "02_corpus_selection" / "fulltext_104_audit.csv"
STATS_JSON = TRACK_ROOT / "03_data_and_audit" / "fulltext_audit_stats.json"


SIGNAL_PATTERNS: dict[str, re.Pattern[str]] = {
    "has_zt": re.compile(r"\b(?:z\s*t|zt\s*max|zt\s*avg|zt\s*ave|figure\s+of\s+merit)\b", re.I),
    "has_zt_avg": re.compile(r"\b(?:zt\s*(?:avg|ave|average)|average\s+zt)\b", re.I),
    "has_seebeck": re.compile(r"\b(?:seebeck|thermopower)\b", re.I),
    "has_pf": re.compile(r"\b(?:power\s+factor|\bpf\b)\b", re.I),
    "has_kappa": re.compile(r"\b(?:thermal\s+conductivity|laser\s+flash|lfa)\b", re.I),
    "has_kappa_l": re.compile(r"\b(?:lattice\s+thermal\s+conductivity|phonon\s+thermal\s+conductivity|κl|κlat|klat)\b", re.I),
    "has_bipolar": re.compile(r"\b(?:bipolar|minority\s+carrier|intrinsic\s+excitation)\b", re.I),
    "has_lorenz": re.compile(r"\b(?:lorenz\s+number|wiedemann[- ]franz)\b", re.I),
    "has_hall": re.compile(r"\b(?:hall\s+(?:measurement|coefficient|carrier|mobility|effect)|carrier\s+concentration|hole\s+concentration)\b", re.I),
    "has_weighted_mu": re.compile(r"\b(?:weighted\s+mobility|quality\s+factor\s+b|spb\s+model|single\s+parabolic\s+band|pisarenko)\b", re.I),
    "has_anisotropy": re.compile(r"\b(?:anisotrop|lotgering|perpendicular\s+to\s+(?:the\s+)?press|parallel\s+to\s+(?:the\s+)?press|in-plane|cross-plane|out-of-plane|pressing\s+direction|texture\s+factor)\b", re.I),
    "has_dislocation": re.compile(r"\b(?:dislocation|burgers\s+vector|low-angle\s+grain\s+boundar)\b", re.I),
    "has_twin": re.compile(r"\b(?:twin\s+boundar|nanotwin|stacking\s+fault)\b", re.I),
    "has_excess_te": re.compile(r"\b(?:excess\s+te|liquid[- ]phase\s+(?:sintering|compaction|extrusion)|te[- ]rich|te\s+vacanc|antisite)\b", re.I),
    "has_second_phase": re.compile(r"\b(?:nanocomposite|composite|secondary\s+phase|second\s+phase|nanoparticle|nanoinclusion|energy\s+filtering|interface\s+barrier)\b", re.I),
    "has_mechanical": re.compile(r"\b(?:vickers|microhardness|hardness|compressive\s+strength|flexural\s+strength|bending\s+strength|fracture\s+toughness|young'?s\s+modulus|nanoindentation)\b", re.I),
    "has_device_cooling": re.compile(r"\b(?:cooling\s+temperature|Δt\s*max|delta\s*t\s*max|thermoelectric\s+cooler|\btec\b|\bteg\b|conversion\s+efficiency|output\s+power|power\s+density|module)\b", re.I),
    "has_process_sps_hp": re.compile(r"\b(?:spark\s+plasma\s+sintering|\bsps\b|hot\s+press|zone\s+melt|melt\s+spin|ball\s+mill|additive\s+manufacturing|3d\s+print|lpbf|pecs|screen\s+print|inkjet|sputter|evaporation|mocvd)\b", re.I),
    "has_stability_reliability": re.compile(r"\b(?:thermal\s+stability|cycling\s+stability|diffusion\s+barrier|contact\s+resistance|service\s+stability|aging|oxidation)\b", re.I),
    "has_control_sample": re.compile(r"\b(?:pristine|undoped|unmodified|unalloyed|control\s+sample|matrix\s+sample|commercial\s+(?:zone[- ]melted|bi|bst)|pure\s+bi)\b", re.I),
}

# Explicit high-precision topic & scope detectors
NON_ENGLISH_RE = re.compile(r"[\u0400-\u04ff]{10,}")  # Cyrillic text
CN_TEXT_RE = re.compile(r"[\u4e00-\u9fff]{30,}")


FLAGSHIP_JOURNALS_EXACT = {
    "science",
    "nature",
    "science advances",
    "nature communications",
    "energy & environmental science",
    "advanced materials",
    "advanced energy materials",
    "advanced functional materials",
    "advanced science",
    "joule",
    "acs nano",
    "nano letters",
    "acs energy letters",
    "small",
    "acta materialia",
    "nano energy",
    "journal of materials chemistry a",
    "acs applied materials & interfaces",
    "acs applied materials &amp; interfaces",
    "journal of power sources",
    "nano research",
    "science china materials",
    "nanoscale",
    "materials today",
    "scripta materialia",
    "chemical engineering journal",
    "npj flexible electronics",
    "applied physics letters",
    "physical review letters",
}


def classify_true_scope(row: dict[str, Any], full_text: str, page_count: int) -> tuple[str, str, str]:
    """Return (refined_form, tier, exclusion_or_role_note) based on title + full text."""
    title = (row.get("title") or "").strip()
    tl = title.lower()
    head = full_text[:8000].lower()
    doi = (row.get("doi") or "").lower()
    cited = int(row.get("cited_by_count") or 0)
    year = int(row.get("pub_year") or 0)
    j_low = (row.get("journal") or "").strip().lower()

    # 1. Competing review articles (must NOT be double-counted as primary experimental data)
    if doi in (
        "10.1002/smsc.202400284",
        "10.1016/j.jpowsour.2025.237722",
        "10.1016/j.rineng.2024.103354",
        "10.3390/s21103437",
    ) or (
        any(k in tl for k in ("review", "perspective"))
        and page_count >= 12
        and not any(k in head[:3000] for k in ("experimental section", "sample preparation", "materials and methods"))
    ):
        return "review_article", "Reference_Review", "竞争综述/评述论文，用于对标定位与背景引证，不重复计入原始实验样本"

    # 2. Pure device/numerical modeling or non-experimental design papers
    if doi in (
        "10.1038/srep24123",
        "10.1038/s41598-025-18143-2",
        "10.3390/en14082339",
        "10.64589/juri/207994",
    ):
        return "device_modeling_only", "Exclude", "纯器件仿真/结构建模论文，无新材料输运实验数据，不入材料主定量库"

    if "n-type" in tl and not any(k in tl for k in ("p-type", "p -type", "sb", "bisbte", "bi0.")):
        return "out_of_scope_ntype", "Exclude", "纯 N 型 Bi2Te3 文献，超出 P 型 Bi_xSb_{2-x}Te_3 主综述范围"

    # 3. Special high-value foundational metrology / theory / device-interface anchors
    if "reference compositions for bismuth telluride" in tl:
        return "metrology_benchmark", "Tier1_Metrology", "Starrydata2 参考成分基准方法学研究，直接支撑综述方法学与对标框架"

    if "lorenz number" in tl or "wiedemann-franz" in tl:
        return "metrology_physics", "Tier1_Metrology", "洛伦兹数异常与热导分解物理机制突破，直接修正传统 κ_L 分离误区"

    if "diffusion barrier" in tl:
        return "device_interface", "Tier1_Device_Interface", "P 型 BST 器件扩散阻挡层高通量筛选，支撑工程化与服役可靠性章节"

    if "electronic structure and transport anisotropy" in tl or "first-principles" in tl:
        return "theory_dft", "Tier1_Theory", "经典第一性原理能带结构与各向异性输运理论奠基文献"

    if doi in ("10.1088/0964-1726/23/10/105002", "10.1038/s41528-026-00534-8"):
        return "device_integration", "Tier2_Device_Integration", "可穿戴/模块化柔性热电器件集成示范，支撑器件转化章节（不与材料本体数据混排）"

    # 4. Marginal / non-English / extreme-condition / low-verifiability papers
    if "high pressures" in tl and "1.8" in tl:
        return "special_extreme", "Tier3_Marginal", "高压/富 Bi 极端条件（Bi1.8Sb0.2Te3）探索性研究，不与常压近室温主数据集混排"

    if NON_ENGLISH_RE.search(full_text[:4000]) or "физика" in j_low or "неорганические" in j_low:
        return "non_english_ru", "Tier3_Marginal", "俄语期刊论文，不纳入核心英文定量基准"

    if any(
        k in j_low
        for k in ("zenodo", "conference", "east european", "vnu journal", "mechanik", "materials sciences and applications", "advanced materials proceedings")
    ) or any(k in doi for k in ("mechanik", "juri", "msa.2012", "amp.2016")):
        return "low_tier_or_prelim", "Tier3_Marginal", "会议文集/区域期刊/预印本草稿，实验细节与同行评议完备度有限，仅作外围参考"

    if CN_TEXT_RE.search(full_text[:4000]) and "aps." in doi:
        return "bulk", "Tier2_Supporting", "《物理学报》中文同行评议实证论文（作低温/织构专项补充）"

    # 5. Refined material form for genuine P-type BST experimental papers
    if any(
        k in tl
        for k in (
            "thin film",
            "thin-film",
            "films",
            "film",
            "membrane",
            "screen-printed",
            "inkjet-printed",
            "flexible",
            "superlattice",
            "coating",
            "fabric",
            "ribbon",
            "heterostructure",
        )
    ):
        if any(k in tl for k in ("pedot", "polymer", "composite", "nanocomposite", "hybrid", "wse2", "pzt", "pvdf", "pbte")):
            form = "thin_film_composite"
        else:
            form = "thin_film"
    elif any(
        k in tl
        for k in (
            "composite",
            "nanocomposite",
            "nanodispersion",
            "nanoparticle",
            "nanodot",
            "perovskite",
            "cluster",
            "sic",
            "sb2o3",
            "sb 2 o 3",
            "sio2",
            "sio 2",
            "cr5te6",
            "crsb",
            "batio3",
            "cu8gese6",
            "znte",
            "sb2si2te6",
            "sb 2 si 2 te 6",
            "prussian blue",
            "amorphous polymer",
            "ink processing",
            "paint thermoelectric",
            "segregation of nite2",
        )
    ):
        form = "composite"
    else:
        form = "bulk"

    is_flagship_journal = j_low in FLAGSHIP_JOURNALS_EXACT

    if year <= 2020 and (
        cited >= 150
        or doi in ("10.1126/science.1156446", "10.1126/science.aaa4166", "10.1126/sciadv.aar5606", "10.1039/c8ee00290h")
    ):
        return form, "Tier1_Classic_Anchor", "奠基/经典里程碑文献（性能演进基准与机制溯源锚点）"
    if year >= 2021 and is_flagship_journal:
        return form, "Tier1_Recent_Core", "2021–2026 顶刊/主流核心实验文献（优先纳入定量数据库与机制深度剖析）"
    if year >= 2021:
        return form, "Tier2_Supporting", "2021–2026 支撑实验文献（按专题补齐工艺/成分/形态对照）"
    return form, "Tier2_Supporting", "2020 年前历史/专项对照文献"


def main() -> None:
    AUDIT_CSV.parent.mkdir(parents=True, exist_ok=True)
    STATS_JSON.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        papers = [
            dict(r)
            for r in conn.execute(
                "SELECT * FROM papers WHERE pdf_path IS NOT NULL AND pdf_path != '' ORDER BY paper_id"
            )
        ]
        extracted_pids = {r[0] for r in conn.execute("SELECT DISTINCT paper_id FROM samples")}

    records: list[dict[str, Any]] = []
    for p in papers:
        pdf_path = PROJECT_ROOT / p["pdf_path"]
        if not pdf_path.is_file():
            continue
        with pymupdf.open(pdf_path) as doc:
            page_count = len(doc)
            full_text = "\n".join(page.get_text() for page in doc)
        char_count = len(full_text)
        is_scanned_low_text = char_count < 1500

        signals = {name: int(bool(pat.search(full_text))) for name, pat in SIGNAL_PATTERNS.items()}
        refined_form, tier, role_note = classify_true_scope(p, full_text, page_count)

        # Count how many of the 4 key characterization pillars appear in text
        pillar_transport = int(signals["has_seebeck"] and signals["has_kappa"] and signals["has_zt"])
        pillar_hall = signals["has_hall"]
        pillar_anisotropy = signals["has_anisotropy"]
        pillar_mechanical = signals["has_mechanical"]
        completeness_score = pillar_transport + pillar_hall + pillar_anisotropy + pillar_mechanical

        rec = {
            "paper_id": p["paper_id"],
            "pub_year": p["pub_year"],
            "cited_by_count": p["cited_by_count"] or 0,
            "doi": p["doi"],
            "first_author": p.get("first_author") or "",
            "journal": p.get("journal") or "",
            "title": p.get("title") or "",
            "era_category": p.get("era_category") or "",
            "db_form_original": p.get("material_form_primary") or "",
            "gemini_refined_form": refined_form,
            "gemini_tier": tier,
            "pages": page_count,
            "text_chars": char_count,
            "is_scanned_low_text": int(is_scanned_low_text),
            "already_in_db_samples": int(p["paper_id"] in extracted_pids),
            "pillar_transport_full": pillar_transport,
            "completeness_4pillars": completeness_score,
            **signals,
            "role_note": role_note,
            "pdf_file": Path(p["pdf_path"]).name,
        }
        records.append(rec)

    fieldnames = list(records[0].keys())
    with AUDIT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(records)

    # Aggregate stats on genuine experimental BST papers (excluding Exclude & Reference_Review)
    exp_records = [
        r
        for r in records
        if r["gemini_tier"] not in ("Exclude", "Reference_Review", "Tier3_Marginal")
        and r["gemini_refined_form"] in ("bulk", "composite", "thin_film", "thin_film_composite")
        and not r["is_scanned_low_text"]
    ]
    bulk_comp = [r for r in exp_records if r["gemini_refined_form"] in ("bulk", "composite")]
    films = [r for r in exp_records if r["gemini_refined_form"] in ("thin_film", "thin_film_composite")]

    def pct(subset: list[dict[str, Any]], key: str) -> dict[str, Any]:
        n = len(subset)
        c = sum(r[key] for r in subset)
        return {"count": c, "total": n, "pct": round(100.0 * c / n, 1) if n else 0.0}

    stats = {
        "total_local_pdfs_audited": len(records),
        "tier_counts": dict(Counter(r["gemini_tier"] for r in records)),
        "refined_form_counts": dict(Counter(r["gemini_refined_form"] for r in records)),
        "experimental_bst_eligible_n": len(exp_records),
        "experimental_bulk_comp_n": len(bulk_comp),
        "experimental_films_n": len(films),
        "signals_all_eligible_bst": {
            "full_transport_S_kappa_ZT": pct(exp_records, "pillar_transport_full"),
            "reports_zt_avg": pct(exp_records, "has_zt_avg"),
            "reports_kappa_L": pct(exp_records, "has_kappa_l"),
            "mentions_bipolar": pct(exp_records, "has_bipolar"),
            "mentions_lorenz_wf": pct(exp_records, "has_lorenz"),
            "reports_hall": pct(exp_records, "has_hall"),
            "mentions_weighted_mu_spb": pct(exp_records, "has_weighted_mu"),
            "mentions_anisotropy_direction": pct(exp_records, "has_anisotropy"),
            "mentions_dislocation": pct(exp_records, "has_dislocation"),
            "mentions_twin": pct(exp_records, "has_twin"),
            "mentions_excess_te_antisite": pct(exp_records, "has_excess_te"),
            "reports_mechanical": pct(exp_records, "has_mechanical"),
            "reports_device_or_cooling": pct(exp_records, "has_device_cooling"),
            "mentions_stability_reliability": pct(exp_records, "has_stability_reliability"),
            "has_in_paper_control": pct(exp_records, "has_control_sample"),
            "all_4_pillars_simultaneous": {
                "count": sum(1 for r in exp_records if r["completeness_4pillars"] == 4),
                "total": len(exp_records),
                "pct": round(100.0 * sum(1 for r in exp_records if r["completeness_4pillars"] == 4) / len(exp_records), 1)
                if exp_records
                else 0.0,
            },
        },
        "bulk_composite_vs_thin_film_gap": {
            "bulk_comp_kappa": pct(bulk_comp, "has_kappa"),
            "bulk_comp_anisotropy": pct(bulk_comp, "has_anisotropy"),
            "bulk_comp_mechanical": pct(bulk_comp, "has_mechanical"),
            "bulk_comp_zt_avg": pct(bulk_comp, "has_zt_avg"),
            "films_kappa": pct(films, "has_kappa"),
            "films_pf": pct(films, "has_pf"),
            "films_mechanical": pct(films, "has_mechanical"),
            "films_device": pct(films, "has_device_cooling"),
        },
    }
    STATS_JSON.write_text(json.dumps(stats, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(stats, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
