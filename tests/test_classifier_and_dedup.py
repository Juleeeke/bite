"""Unit tests for DOI normalization, deduplication, and BST paper classification."""

from bst_review.config import load_search_config
from bst_review.literature.classifier import PaperClassifier
from bst_review.literature.clients import normalize_doi, reconstruct_openalex_abstract
from bst_review.literature.retrieve import deduplicate_and_merge


def test_normalize_doi():
    assert normalize_doi("https://doi.org/10.1126/SCIENCE.1156446") == "10.1126/science.1156446"
    assert normalize_doi("doi: 10.1039/c8ee00290h.") == "10.1039/c8ee00290h"
    assert normalize_doi("not-a-doi") is None
    assert normalize_doi(None) is None


def test_reconstruct_openalex_abstract():
    inv = {"Thermoelectric": [0], "Bi0.5Sb1.5Te3": [1], "alloy": [2]}
    assert reconstruct_openalex_abstract(inv) == "Thermoelectric Bi0.5Sb1.5Te3 alloy"
    assert reconstruct_openalex_abstract(None) == ""


def test_deduplicate_and_merge_combines_crossref_and_openalex():
    recs = [
        {
            "doi": "https://doi.org/10.1126/science.1156446",
            "title": "High-Thermoelectric Performance of Nanostructured Bismuth Antimony Telluride Bulk Alloys",
            "pub_year": 2008,
            "cited_by_count": 5000,
            "abstract": "",
            "source_api": "crossref",
            "query_id": "F1",
            "is_open_access": False,
        },
        {
            "doi": "10.1126/science.1156446",
            "openalex_id": "https://openalex.org/W1",
            "title": "High-Thermoelectric Performance of Nanostructured Bismuth Antimony Telluride Bulk Alloys",
            "pub_year": 2008,
            "cited_by_count": 6100,
            "abstract": "Nanostructured p-type BiSbTe bulk alloy achieves peak ZT.",
            "source_api": "openalex",
            "query_id": "F2",
            "is_open_access": True,
        },
    ]
    merged = deduplicate_and_merge(recs)
    assert len(merged) == 1
    assert merged[0]["source_apis"] == "crossref;openalex"
    assert merged[0]["cited_by_count"] == 6100
    assert merged[0]["is_open_access"] is True
    assert "Nanostructured" in merged[0]["abstract"]


def test_classifier_separates_forms_and_rejects_unrelated():
    clf = PaperClassifier(load_search_config())

    bulk_rec = {
        "title": "Dense dislocation arrays in spark plasma sintered p-type Bi0.5Sb1.5Te3 bulk thermoelectrics",
        "abstract": "Liquid-phase compaction lowers lattice thermal conductivity and improves hardness.",
        "pub_year": 2024,
        "cited_by_count": 12,
        "doc_type": "article",
    }
    res_bulk = clf.classify(bulk_rec)
    assert res_bulk["is_relevant"] is True
    assert res_bulk["material_form_primary"] == "bulk"
    assert res_bulk["era_category"] == "recent_2021_2026"
    assert "dislocation_and_nanostructure" in res_bulk["modification_tags"]
    assert "mechanical_enhancement" in res_bulk["modification_tags"]

    film_rec = {
        "title": "Magnetron sputtered p-type Bi0.4Sb1.6Te3 thin films with enhanced power factor",
        "abstract": "In-plane Seebeck coefficient and electrical conductivity were measured.",
        "pub_year": 2023,
        "cited_by_count": 8,
        "doc_type": "article",
    }
    res_film = clf.classify(film_rec)
    assert res_film["is_relevant"] is True
    assert res_film["material_form_primary"] == "thin_film"

    comp_rec = {
        "title": "SiC nanoparticle-dispersed Bi0.5Sb1.5Te3 nanocomposites for thermoelectric cooling",
        "abstract": "Composite engineering improves fracture toughness and ZT.",
        "pub_year": 2025,
        "cited_by_count": 3,
        "doc_type": "article",
    }
    res_comp = clf.classify(comp_rec)
    assert res_comp["is_relevant"] is True
    assert res_comp["material_form_primary"] == "composite"

    non_bst_rec = {
        "title": "High thermoelectric cooling performance of n-type Mg3Bi2-based materials",
        "abstract": "Outperforms commercial p-type Bi0.5Sb1.5Te3 in cooling applications.",
        "pub_year": 2019,
        "cited_by_count": 850,
        "doc_type": "article",
    }
    res_non = clf.classify(non_bst_rec)
    assert res_non["is_relevant"] is False
