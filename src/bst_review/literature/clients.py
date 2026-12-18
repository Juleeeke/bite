"""OpenAlex and Crossref REST API clients for legal scholarly metadata retrieval."""

from __future__ import annotations

import html
import re
import time
from typing import Any

import requests

DOI_PATTERN = re.compile(r"^10\.\d{4,9}/\S+$", re.IGNORECASE)
JATS_TAG_PATTERN = re.compile(r"<[^>]+>")


def normalize_doi(raw_doi: str | None) -> str | None:
    """Normalize a DOI to lowercase bare identifier (e.g., '10.1126/science.1156446')."""
    if not raw_doi or not isinstance(raw_doi, str):
        return None
    doi = raw_doi.strip()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi, flags=re.IGNORECASE)
    doi = re.sub(r"^doi:\s*", "", doi, flags=re.IGNORECASE)
    doi = doi.strip().rstrip(".,;)").lower()
    if not doi or not DOI_PATTERN.match(doi):
        return None
    return doi


def clean_abstract_text(text: str | None) -> str:
    """Strip JATS XML tags and normalize whitespace in abstracts."""
    if not text or not isinstance(text, str):
        return ""
    cleaned = JATS_TAG_PATTERN.sub(" ", text)
    cleaned = html.unescape(cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned


def reconstruct_openalex_abstract(inverted_index: dict[str, list[int]] | None) -> str:
    """Reconstruct plain-text abstract from OpenAlex abstract_inverted_index."""
    if not inverted_index or not isinstance(inverted_index, dict):
        return ""
    positions: list[tuple[int, str]] = []
    for word, idxs in inverted_index.items():
        if not isinstance(idxs, list):
            continue
        for pos in idxs:
            positions.append((pos, word))
    if not positions:
        return ""
    positions.sort(key=lambda item: item[0])
    return clean_abstract_text(" ".join(word for _, word in positions))


class BaseScholarClient:
    """Shared HTTP retry and polite rate-limiting base client."""

    def __init__(
        self,
        mailto: str,
        user_agent: str,
        timeout_seconds: int = 30,
        max_retries: int = 3,
        backoff_seconds: float = 1.5,
        rate_limit_delay: float = 0.25,
    ) -> None:
        self.mailto = mailto
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self.backoff_seconds = backoff_seconds
        self.rate_limit_delay = rate_limit_delay
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": user_agent,
                "Accept": "application/json",
            }
        )

    def _get_json(self, url: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        last_exc: Exception | None = None
        for attempt in range(1, self.max_retries + 1):
            try:
                resp = self.session.get(url, params=params, timeout=self.timeout_seconds)
                if resp.status_code in (429, 500, 502, 503, 504):
                    sleep_s = self.backoff_seconds * (2 ** (attempt - 1))
                    time.sleep(sleep_s)
                    continue
                resp.raise_for_status()
                time.sleep(self.rate_limit_delay)
                return resp.json()
            except requests.RequestException as exc:
                last_exc = exc
                sleep_s = self.backoff_seconds * (2 ** (attempt - 1))
                time.sleep(sleep_s)
        raise RuntimeError(f"HTTP GET failed after {self.max_retries} attempts for {url}: {last_exc}")


class OpenAlexClient(BaseScholarClient):
    """Client for OpenAlex Works API (https://api.openalex.org/works)."""

    BASE_URL = "https://api.openalex.org/works"

    def search_works(
        self,
        search_query: str,
        year_start: int,
        year_end: int,
        max_results: int = 50,
        sort: str = "relevance_score:desc",
        query_id: str = "",
        use_title_abstract_filter: bool = False,
    ) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
        """Return (parsed_records, raw_items) from OpenAlex."""
        parsed: list[dict[str, Any]] = []
        raw_items: list[dict[str, Any]] = []
        per_page = min(50, max_results)
        page = 1

        while len(parsed) < max_results:
            filter_parts = [
                f"from_publication_date:{year_start}-01-01",
                f"to_publication_date:{year_end}-12-31",
            ]
            params: dict[str, Any] = {
                "sort": sort,
                "per-page": per_page,
                "page": page,
                "mailto": self.mailto,
            }
            if use_title_abstract_filter:
                filter_parts.append(f"title_and_abstract.search:{search_query}")
            else:
                params["search"] = search_query
            params["filter"] = ",".join(filter_parts)

            payload = self._get_json(self.BASE_URL, params=params)
            results = payload.get("results", [])
            if not results:
                break
            for item in results:
                raw_items.append(item)
                parsed.append(self._parse_item(item, query_id=query_id))
                if len(parsed) >= max_results:
                    break
            if len(results) < per_page:
                break
            page += 1

        return parsed, raw_items

    @staticmethod
    def _parse_item(item: dict[str, Any], query_id: str = "") -> dict[str, Any]:
        doi = normalize_doi(item.get("doi"))
        authorships = item.get("authorships") or []
        author_names = [
            a.get("author", {}).get("display_name", "").strip()
            for a in authorships
            if isinstance(a, dict) and a.get("author", {}).get("display_name")
        ]
        primary_loc = item.get("primary_location") or {}
        source = primary_loc.get("source") or {}
        biblio = item.get("biblio") or {}
        first_page = biblio.get("first_page") or ""
        last_page = biblio.get("last_page") or ""
        pages = f"{first_page}-{last_page}".strip("-") if (first_page or last_page) else ""

        oa_info = item.get("open_access") or {}
        oa_url = oa_info.get("oa_url") or primary_loc.get("pdf_url") or ""

        return {
            "doi": doi,
            "openalex_id": item.get("id") or "",
            "title": clean_abstract_text(item.get("display_name") or item.get("title") or ""),
            "authors": "; ".join(author_names),
            "first_author": author_names[0] if author_names else "",
            "journal": source.get("display_name") or "",
            "pub_year": item.get("publication_year"),
            "pub_date": item.get("publication_date") or "",
            "volume": str(biblio.get("volume") or ""),
            "issue": str(biblio.get("issue") or ""),
            "pages": pages,
            "abstract": reconstruct_openalex_abstract(item.get("abstract_inverted_index")),
            "cited_by_count": item.get("cited_by_count"),
            "is_open_access": bool(oa_info.get("is_oa", False)),
            "oa_url": oa_url,
            "doc_type": item.get("type") or "",
            "source_api": "openalex",
            "query_id": query_id,
        }


class CrossrefClient(BaseScholarClient):
    """Client for Crossref Works API (https://api.crossref.org/works)."""

    BASE_URL = "https://api.crossref.org/works"

    def search_works(
        self,
        query: str,
        year_start: int,
        year_end: int,
        max_results: int = 40,
        sort: str = "relevance",
        query_id: str = "",
    ) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
        """Return (parsed_records, raw_items) from Crossref."""
        parsed: list[dict[str, Any]] = []
        raw_items: list[dict[str, Any]] = []
        rows = min(50, max_results)
        offset = 0

        while len(parsed) < max_results:
            params = {
                "query.bibliographic": query,
                "filter": f"from-pub-date:{year_start}-01-01,until-pub-date:{year_end}-12-31,type:journal-article",
                "rows": rows,
                "offset": offset,
                "sort": sort,
                "mailto": self.mailto,
            }
            payload = self._get_json(self.BASE_URL, params=params)
            items = (payload.get("message") or {}).get("items") or []
            if not items:
                break
            for item in items:
                raw_items.append(item)
                parsed.append(self._parse_item(item, query_id=query_id))
                if len(parsed) >= max_results:
                    break
            if len(items) < rows:
                break
            offset += rows

        return parsed, raw_items

    def fetch_by_doi(self, doi: str) -> dict[str, Any] | None:
        norm = normalize_doi(doi)
        if not norm:
            return None
        payload = self._get_json(f"{self.BASE_URL}/{norm}", params={"mailto": self.mailto})
        item = payload.get("message")
        if not item:
            return None
        return self._parse_item(item, query_id="doi_lookup")

    @staticmethod
    def _extract_pub_date(item: dict[str, Any]) -> tuple[int | None, str]:
        for key in ("published-print", "published-online", "published", "issued", "created"):
            date_obj = item.get(key) or {}
            parts = date_obj.get("date-parts")
            if parts and isinstance(parts, list) and parts[0]:
                ymd = parts[0]
                year = int(ymd[0]) if ymd[0] else None
                month = int(ymd[1]) if len(ymd) > 1 and ymd[1] else 1
                day = int(ymd[2]) if len(ymd) > 2 and ymd[2] else 1
                return year, f"{year:04d}-{month:02d}-{day:02d}" if year else ""
        return None, ""

    @classmethod
    def _parse_item(cls, item: dict[str, Any], query_id: str = "") -> dict[str, Any]:
        doi = normalize_doi(item.get("DOI"))
        title_list = item.get("title") or []
        title = clean_abstract_text(title_list[0]) if title_list else ""
        container_list = item.get("container-title") or []
        journal = container_list[0] if container_list else ""

        author_names: list[str] = []
        for author in item.get("author") or []:
            given = (author.get("given") or "").strip()
            family = (author.get("family") or "").strip()
            full = f"{given} {family}".strip() or (author.get("name") or "").strip()
            if full:
                author_names.append(full)

        pub_year, pub_date = cls._extract_pub_date(item)

        return {
            "doi": doi,
            "openalex_id": "",
            "title": title,
            "authors": "; ".join(author_names),
            "first_author": author_names[0] if author_names else "",
            "journal": journal,
            "pub_year": pub_year,
            "pub_date": pub_date,
            "volume": str(item.get("volume") or ""),
            "issue": str(item.get("issue") or ""),
            "pages": str(item.get("page") or ""),
            "abstract": clean_abstract_text(item.get("abstract") or ""),
            "cited_by_count": item.get("is-referenced-by-count"),
            "is_open_access": False,
            "oa_url": "",
            "doc_type": item.get("type") or "",
            "source_api": "crossref",
            "query_id": query_id,
        }
