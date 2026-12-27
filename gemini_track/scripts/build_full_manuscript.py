#!/usr/bin/env python3
"""Assemble complete 8-section review monograph, audit citations/markup, and render PDF."""

from __future__ import annotations

import re
import sys
from pathlib import Path
import pymupdf

ROOT = Path("/Users/juleyau/code/综述/gemini_track")
DRAFTS = ROOT / "05_manuscript_drafts"
sys.path.insert(0, str(ROOT / "scripts"))
from render_md_to_pdf import render_md_to_pdf  # noqa: E402

CHAPTER_FILES = [
    "S01_Introduction.md",
    "S02_Metrology_Anisotropy_Lorenz.md",
    "S03_Electronic_Transport_Bipolar.md",
    "S04_Phonon_and_Composite_Engineering.md",
    "S05_Processing_Microstructure_Texture.md",
    "S06_Thin_Films_and_Flexible_TE.md",
    "S07_Mechanics_Interfaces_Reliability.md",
    "S08_Data_Gaps_MRC_BST_Outlook.md",
]
REF_FILE = "S00_Master_References.md"


def parse_citations(text: str) -> set[int]:
    cited: set[int] = set()
    for m in re.findall(r"\[([0-9,–-]+)\]", text):
        for part in m.split(","):
            part = part.strip()
            if "–" in part or "-" in part:
                a, b = re.split(r"[–-]", part)
                if a.isdigit() and b.isdigit():
                    cited.update(range(int(a), int(b) + 1))
            elif part.isdigit():
                cited.add(int(part))
    return cited


def main() -> None:
    sections_text = []
    all_cited: set[int] = set()
    total_body_chars = 0

    for fn in CHAPTER_FILES:
        t = (DRAFTS / fn).read_text(encoding="utf-8").strip()
        sections_text.append(t)
        all_cited.update(parse_citations(t))
        total_body_chars += len(t)

    ref_text = (DRAFTS / REF_FILE).read_text(encoding="utf-8").strip()
    defined_refs = {int(n) for n in re.findall(r"<p>\[(\d+)\]", ref_text)}

    missing_in_refs = sorted(all_cited - defined_refs)
    unused_in_refs = sorted(defined_refs - all_cited)
    assert not missing_in_refs, f"Cited but missing in Master References: {missing_in_refs}"
    assert not unused_in_refs, f"Defined in Master References but uncited: {unused_in_refs}"
    print(f"Citation Audit PASS: 1-to-1 bijection across {len(defined_refs)} verified references [1..{max(defined_refs)}].")

    # Verify all 10 figures are embedded cleanly
    full_md = "\n\n---\n\n".join(sections_text + [ref_text]) + "\n"
    imgs = re.findall(r'<img src="([^"]+)"', full_md)
    assert len(imgs) == 10, f"Expected 10 embedded figures, found {len(imgs)}: {imgs}"
    for rel in imgs:
        p = (DRAFTS / rel).resolve()
        assert p.is_file(), f"Missing embedded figure file: {p}"
    print(f"Figure Audit PASS: all {len(imgs)} high-DPI figures resolved and present.")

    out_md = DRAFTS / "Full_Review_Manuscript_Complete.md"
    out_pdf = DRAFTS / "Full_Review_Manuscript_Complete.pdf"
    out_md.write_text(full_md, encoding="utf-8")
    print(f"Assembled {out_md.name} ({len(full_md):,} chars; body {total_body_chars:,} chars)")

    render_md_to_pdf(
        out_md,
        out_pdf,
        header_left="Beyond Peak ZT: p-Type BiₓSb₂₋ₓTe₃ Critical Review (Full Monograph)",
        header_right="Sections 1–8 · 10 Figs · 8 Tables · 94 Verified Refs",
    )

    doc = pymupdf.open(out_pdf)
    pdf_txt = "\n".join(pg.get_text() for pg in doc)
    stray_bold = pdf_txt.count("**")
    stray_dollar = pdf_txt.count("$")
    print(
        f"PDF Audit: {out_pdf.name} | {len(doc)} pages | {out_pdf.stat().st_size / (1024*1024):.2f} MB | "
        f"stray '**': {stray_bold} | stray '$': {stray_dollar}"
    )

    preview_dir = Path(
        "/Users/juleyau/.gemini/antigravity/brain/215ca256-3d0d-44af-8186-d213848e9066/scratch/full_monograph_preview"
    )
    preview_dir.mkdir(parents=True, exist_ok=True)
    for old in preview_dir.glob("*.png"):
        old.unlink()
    for i, pg in enumerate(doc):
        pg.get_pixmap(dpi=135).save(preview_dir / f"page_{i+1:02d}.png")
    print(f"Rasterized {len(doc)} preview PNGs to {preview_dir}")


if __name__ == "__main__":
    main()
