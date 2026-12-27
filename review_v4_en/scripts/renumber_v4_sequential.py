#!/usr/bin/env python3
"""
Strict sequential reference renumbering engine (Priority 4):
1. Parses BST_Review_v4_EN_Manuscript.md top-to-bottom (excluding ## References)
   to determine the exact first-appearance order of all 219 citations.
2. Produces canonical bijection old_num -> new_num (1..219), saving:
   - data/v4_ref_remap.json (old->new mapping, for figure scripts!)
   - data/v4_outer_refs_seq.json (reordered 219 refs)
3. Rewrites EVERY citation bracket (expanding ranges, remapping, sorting, and
   cleanly re-compressing consecutive runs like [1, 2, 3, 4] -> [1–4]) and
   reorders the References section in:
   - BST_Review_v4_EN_Manuscript.md
   - BST_Review_v4_ZH_Manuscript.md
   - BST_Review_v4_EN_SI.md
4. Verifies 100% continuity (Introduction starts with [1–...], 0 gaps, 219/219 exact!).
"""
import json
import re
from pathlib import Path

ROOT = Path("/Users/juleyau/code/综述/review_v4_en")
DATA = ROOT / "data"

CITE_RE = re.compile(r"\[(\d+(?:[–\-]\d+)?(?:,\s*\d+(?:[–\-]\d+)?)*)\]")


def parse_nums(inside: str) -> list[int]:
    out = []
    for chunk in re.split(r",\s*", inside.strip()):
        if "–" in chunk or "-" in chunk:
            a, b = re.split(r"[–\-]", chunk)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(chunk))
    return out


def compress_nums(nums: list[int]) -> str:
    s = sorted(set(nums))
    if not s:
        return ""
    ranges = []
    start = prev = s[0]
    for x in s[1:]:
        if x == prev + 1:
            prev = x
        else:
            ranges.append((start, prev))
            start = prev = x
    ranges.append((start, prev))
    parts = []
    for a, b in ranges:
        if b - a >= 2:
            parts.append(f"{a}–{b}")
        elif b == a + 1:
            parts.append(f"{a}, {b}")
        else:
            parts.append(str(a))
    return ", ".join(parts)


def remap_text_citations(text: str, remap: dict[int, int]) -> str:
    # Protect inline math & URLs & Markdown tables? Actually brackets [1, 2] never clash with math/URLs
    # except [0.70, 1.00] (decimals) or [a-z] — CITE_RE matches ONLY integer lists/ranges!
    # Also protect [Ref. 57] -> "Ref. [57]" style already handled, check `Ref. 57` inside SI:
    def repl_bracket(m):
        nums = parse_nums(m.group(1))
        if all(1 <= x <= 219 for x in nums):
            mapped = [remap[x] for x in nums]
            return f"[{compress_nums(mapped)}]"
        return m.group(0)

    out = CITE_RE.sub(repl_bracket, text)
    # Also handle "[Ref. 57]" or "[Refs. 62, 64, 88]" in SI if any
    def repl_ref_br(m):
        prefix = m.group(1)
        nums = parse_nums(m.group(2))
        if all(1 <= x <= 219 for x in nums):
            mapped = [remap[x] for x in nums]
            return f"[{prefix}{compress_nums(mapped)}]"
        return m.group(0)
    out = re.sub(r"\[(Refs?\.\s*)(\d+(?:[–\-]\d+)?(?:,\s*\d+(?:[–\-]\d+)?)*)\]", repl_ref_br, out)
    return out


def reorder_references_block(ref_block: str, remap: dict[int, int]) -> str:
    entries = {}
    for ln in ref_block.strip().splitlines():
        s = ln.strip()
        if not s:
            continue
        m = re.match(r"^\[(\d+)\]\s+(.+)$", s)
        if m:
            old_n = int(m.group(1))
            entries[remap[old_n]] = m.group(2)
    assert len(entries) == 219, f"Expected 219 ref entries, got {len(entries)}"
    return "\n\n".join(f"[{k}] {entries[k]}" for k in range(1, 220))


def main():
    en_path = ROOT / "BST_Review_v4_EN_Manuscript.md"
    zh_path = ROOT / "BST_Review_v4_ZH_Manuscript.md"
    si_path = ROOT / "BST_Review_v4_EN_SI.md"

    en_txt = en_path.read_text(encoding="utf-8")
    en_body, en_refs = en_txt.split("## References", 1)

    # 1. Discover exact first-appearance order in EN body!
    order = []
    seen = set()
    for m in CITE_RE.finditer(en_body):
        for x in parse_nums(m.group(1)):
            if 1 <= x <= 219 and x not in seen:
                seen.add(x)
                order.append(x)

    assert len(order) == 219, f"Expected 219 unique refs in EN body, found {len(order)}"
    remap = {old_n: new_n for new_n, old_n in enumerate(order, 1)}

    # Save remap JSON for figures!
    (DATA / "v4_ref_remap.json").write_text(json.dumps({str(k): v for k, v in remap.items()}, indent=2), encoding="utf-8")

    # Save reordered outer refs JSON
    orig_refs = json.loads((DATA / "v4_outer_refs.json").read_text(encoding="utf-8"))
    seq_refs = []
    for r in orig_refs:
        nr = dict(r)
        nr["old_num"] = r["num"]
        nr["num"] = remap[r["num"]]
        seq_refs.append(nr)
    seq_refs.sort(key=lambda x: x["num"])
    (DATA / "v4_outer_refs_seq.json").write_text(json.dumps(seq_refs, indent=2, ensure_ascii=False), encoding="utf-8")

    # 2. Rewrite EN manuscript
    en_body_new = remap_text_citations(en_body, remap)
    en_refs_new = reorder_references_block(en_refs, remap)
    en_path.write_text(en_body_new + "## References\n\n" + en_refs_new + "\n", encoding="utf-8")

    # 3. Rewrite ZH manuscript (if present)
    if zh_path.exists():
        zh_txt = zh_path.read_text(encoding="utf-8")
        zh_body, zh_refs = zh_txt.split("## 参考文献", 1)
        zh_body_new = remap_text_citations(zh_body, remap)
        zh_refs_new = reorder_references_block(zh_refs, remap)
        zh_path.write_text(zh_body_new + "## 参考文献\n\n" + zh_refs_new + "\n", encoding="utf-8")

    # 4. Rewrite SI
    if si_path.exists():
        si_txt = si_path.read_text(encoding="utf-8")
        si_new = remap_text_citations(si_txt, remap)
        si_path.write_text(si_new, encoding="utf-8")

    # 5. Strict sequential integrity verification on EN body!
    first_seen = []
    s_check = set()
    for m in CITE_RE.finditer(en_body_new):
        for x in parse_nums(m.group(1)):
            if 1 <= x <= 219 and x not in s_check:
                s_check.add(x)
                first_seen.append(x)
    assert first_seen == list(range(1, 220)), f"NOT strictly sequential! First mismatch around {first_seen[:25]}"
    print("STRICT SEQUENTIAL RENUMBERING [1]..[219] VERIFIED 100%!")
    print("  First 15 citation tokens in EN Intro:", [m.group(0) for m in list(CITE_RE.finditer(en_body_new))[:10]])
    print("  Key remapped IDs:", {k: remap[k] for k in [11, 16, 18, 22, 24, 25, 26, 29, 31, 33, 38, 39, 46, 52, 54, 57, 62, 68, 84, 88, 92, 106, 110, 111, 115, 123, 126, 143, 145, 146, 201]})


if __name__ == "__main__":
    main()
