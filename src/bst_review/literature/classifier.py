"""Rule-based relevance scoring and classification for P-type Bi_xSb_{2-x}Te_3 literature."""

from __future__ import annotations

import re
from typing import Any


def _normalize_text(text: str | None) -> str:
    if not text:
        return ""
    lowered = text.lower()
    # Normalize unicode subscripts/dashes for robust formula matching
    trans = str.maketrans(
        {
            "₀": "0",
            "₁": "1",
            "₂": "2",
            "₃": "3",
            "₄": "4",
            "₅": "5",
            "₆": "6",
            "₇": "7",
            "₈": "8",
            "₉": "9",
            "ₓ": "x",
            "−": "-",
            "–": "-",
            "—": "-",
        }
    )
    return re.sub(r"\s+", " ", lowered.translate(trans)).strip()


def _contains_any(text: str, keywords: list[str]) -> list[str]:
    matched = []
    for kw in keywords:
        kw_norm = _normalize_text(kw)
        if not kw_norm:
            continue
        # Use word-boundary matching for short tokens (<= 3 chars like 'sps', 'zt', 'cnt', 'mbe')
        if len(kw_norm) <= 3 and kw_norm.isalnum():
            if re.search(rf"\b{re.escape(kw_norm)}\b", text):
                matched.append(kw)
        elif kw_norm in text:
            matched.append(kw)
    return matched


BST_FORMULA_RE = re.compile(
    r"(?:bi\s*[01x](?:\.\d+)?\s*sb\s*[012](?:-[x]|(?:\.\d+))?\s*te\s*3(?:\.\d+)?|"
    r"\(\s*bi\s*,\s*sb\s*\)\s*2\s*te\s*3|"
    r"bi\s*2\s*te\s*3\s*[-–/]\s*sb\s*2\s*te\s*3|"
    r"sb\s*2\s*te\s*3\s*[-–/]\s*bi\s*2\s*te\s*3|"
    r"bi\s*2\s*te\s*3\s*/\s*sb\s*2\s*te\s*3)",
    re.IGNORECASE,
)

OTHER_PRIMARY_SYSTEM_RE = re.compile(
    r"\b(?:mg\s*3\s*bi\s*2|mg\s*3\s*sb\s*2|snse|pbte|pbse|cu\s*2\s*se|ag\s*2\s*se|ag\s*2\s*te|"
    r"gese|gete|znsb|skutterudite|half-heusler|clathrate|bi\s*2\s*te\s*2\.\d*\s*se\s*0?\.\d*)\b",
    re.IGNORECASE,
)


class PaperClassifier:
    """Classifies retrieved papers by BST relevance, material form, modification strategy, and era."""

    def __init__(self, search_config: dict[str, Any]) -> None:
        self.rules = search_config["classification_rules"]
        self.foundational_min_citations = int(
            search_config.get("foundational_queries", {}).get("min_citations_for_classic", 150)
        )

    def classify(self, record: dict[str, Any]) -> dict[str, Any]:
        title_norm = _normalize_text(record.get("title", ""))
        abstract_norm = _normalize_text(record.get("abstract", ""))
        combined = f"{title_norm} {abstract_norm}".strip()

        bst_hits_title = _contains_any(title_norm, self.rules["relevance_must_match_any"])
        if BST_FORMULA_RE.search(title_norm):
            bst_hits_title.append("bst_formula_regex")

        bst_hits_all = _contains_any(combined, self.rules["relevance_must_match_any"])
        if BST_FORMULA_RE.search(combined):
            bst_hits_all.append("bst_formula_regex")

        # Also recognize title mentioning both Bi2Te3 and Sb2Te3 (e.g., superlattices / solid solutions)
        if ("bi2te3" in title_norm or "bi 2 te 3" in title_norm) and (
            "sb2te3" in title_norm or "sb 2 te 3" in title_norm
        ):
            bst_hits_title.append("bi2te3_and_sb2te3")
            bst_hits_all.append("bi2te3_and_sb2te3")

        te_hits_all = _contains_any(combined, self.rules["relevance_thermoelectric_terms"])
        exclude_hits = _contains_any(combined, self.rules["exclude_if_only_matches"])

        # Relevance score (0..100)
        score = 0
        if bst_hits_title:
            score += 50
        elif bst_hits_all:
            score += 25
        if te_hits_all:
            score += min(35, 15 + 5 * len(te_hits_all))
        if "p-type" in combined or "bi0.5sb1.5te3" in combined or "bi0.4sb1.6te3" in combined:
            score += 15

        # Penalize papers whose title clearly targets n-type or another thermoelectric system without BST in title
        if not bst_hits_title:
            if "n-type" in title_norm and "p-type" not in title_norm:
                score -= 45
            if OTHER_PRIMARY_SYSTEM_RE.search(title_norm):
                score -= 45
        if exclude_hits and not te_hits_all:
            score -= 50
        score = max(0, min(100, score))

        is_relevant = bool(bst_hits_all and te_hits_all and score >= 45)

        # Material form classification (explicit separation: review, thin_film, composite, bulk, device_or_flexible)
        form_kw = self.rules["material_form_keywords"]
        review_hits = _contains_any(title_norm, form_kw["review"]) or (
            record.get("doc_type") in ("review", "book-chapter")
        )
        thin_film_hits = _contains_any(combined, form_kw["thin_film"])
        composite_hits = _contains_any(combined, form_kw["composite"])
        bulk_hits = _contains_any(combined, form_kw["bulk"])
        device_hits = _contains_any(combined, form_kw["device_or_flexible"])

        if review_hits:
            material_form_primary = "review"
        elif _contains_any(title_norm, form_kw["thin_film"]) or (thin_film_hits and not bulk_hits):
            material_form_primary = "thin_film"
        elif _contains_any(title_norm, form_kw["composite"]) or (
            composite_hits and len(composite_hits) >= 2
        ):
            material_form_primary = "composite"
        elif bulk_hits or bst_hits_title:
            material_form_primary = "bulk"
        elif device_hits:
            material_form_primary = "device_or_flexible"
        else:
            material_form_primary = "unclassified"

        # Modification strategy tags
        mod_tags: list[str] = []
        for tag, keywords in self.rules["modification_strategy_keywords"].items():
            if _contains_any(combined, keywords):
                mod_tags.append(tag)

        # Era classification
        pub_year = record.get("pub_year")
        cited_by = record.get("cited_by_count")
        cited_num = int(cited_by) if cited_by is not None and str(cited_by).isdigit() else 0
        if pub_year is not None and 2021 <= int(pub_year) <= 2026:
            era_category = "recent_2021_2026"
        elif pub_year is not None and int(pub_year) <= 2020 and cited_num >= self.foundational_min_citations:
            era_category = "foundational_classic"
        else:
            era_category = "historical_other"

        enriched = dict(record)
        enriched["relevance_score"] = score
        enriched["is_relevant"] = is_relevant
        enriched["material_form_primary"] = material_form_primary
        enriched["modification_tags"] = ";".join(sorted(set(mod_tags)))
        enriched["era_category"] = era_category
        return enriched
