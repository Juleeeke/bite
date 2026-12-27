#!/usr/bin/env python3
"""
Deterministic bibliography compiler and full-consistency auditor for Stage 3 manuscript.
1. Reads BST_RT_Migration_Review_EN_draft.md containing [@doi:...] tokens.
2. Validates every DOI against Crossref-verified literature_pool_verified.csv.
3. Numbers citations strictly in order of first appearance [1], [2], ...
   collapsing consecutive runs (e.g. [12-15]) and generating the complete References section.
4. Outputs clean BST_RT_Migration_Review_EN.md and runs comprehensive consistency checks
   on citations, section word counts, numeric alignment with Stage 2 CSVs, figure existence,
   and zero internal engineering ID leakage.
"""
import csv, json, re, html
from pathlib import Path
from collections import Counter

RT = Path(__file__).resolve().parents[1]
POOL_CSV = RT / 'data/literature_pool_verified.csv'
DRAFT_MD = RT / 'manuscript/BST_RT_Migration_Review_EN_draft.md'
FINAL_MD = RT / 'manuscript/BST_RT_Migration_Review_EN.md'
SI_MD    = RT / 'manuscript/BST_RT_Migration_SI_EN.md'
FIG_DIR  = RT / 'figures'

def collapse_nums(nums):
    nums = sorted(set(nums))
    if not nums:
        return ''
    ranges = []
    start = prev = nums[0]
    for n in nums[1:]:
        if n == prev + 1:
            prev = n
        else:
            ranges.append(f"{start}–{prev}" if prev - start >= 2 else (f"{start},{prev}" if prev > start else f"{start}"))
            start = prev = n
    ranges.append(f"{start}–{prev}" if prev - start >= 2 else (f"{start},{prev}" if prev > start else f"{start}"))
    return '[' + ','.join(ranges) + ']'

def clean_text(s):
    s = html.unescape(s or '')
    s = re.sub(r'<[^>]+>', '', s)
    # Clean legacy IEEE /sub X/, /sup X/ and OSTI {sub X}, [sub X] markup
    s = re.sub(r'/(?:sub|sup)\s+([^/]+)/', r'\1', s, flags=re.I)
    s = re.sub(r'[\[{](?:sub|sup)\s+([^\}\]]+)[\]}]', r'\1', s, flags=re.I)
    s = re.sub(r'\s+-\s+based\b', '-based', s)
    # Separate chemical formulas glued directly to lowercase English words (e.g. Te3nanoparticles, Sexalloys)
    s = re.sub(r'(Bi0\.5Sb1\.5Te3)(nanoparticles)\b', r'\1 \2', s)
    s = re.sub(r'(Bi2Te3[−\-]xSex)(alloys)\b', r'\1 \2', s)
    s = re.sub(r'\bBI2TE3/SB2TE3\b', 'Bi2Te3/Sb2Te3', s)
    return re.sub(r'\s+', ' ', s).strip()

def compile_manuscript():
    pool_rows = list(csv.DictReader(open(POOL_CSV, encoding='utf-8-sig')))
    pool_by_doi = {r['doi'].strip().lower(): r for r in pool_rows if r.get('doi')}

    draft = DRAFT_MD.read_text(encoding='utf-8')
    doi_to_num = {}
    ordered_dois = []
    missing_dois = []

    cite_pat = re.compile(r'\[@doi:([^\]]+)\]')

    def repl(m):
        raw = m.group(1)
        # Support semicolon-separated multiple DOIs: [@doi:10.xxx; @doi:10.yyy] without breaking SICI DOIs containing ';'
        parts = [p.strip().replace('@doi:', '').strip().lower() for p in re.split(r';\s*@doi:', raw) if p.strip()]
        nums = []
        for d in parts:
            if d not in pool_by_doi:
                missing_dois.append(d)
                continue
            if d not in doi_to_num:
                doi_to_num[d] = len(ordered_dois) + 1
                ordered_dois.append(d)
            nums.append(doi_to_num[d])
        return collapse_nums(nums)

    body = cite_pat.sub(repl, draft)
    if missing_dois:
        print(f"ERROR: {len(missing_dois)} DOIs NOT FOUND in literature_pool_verified.csv:")
        for d in sorted(set(missing_dois)):
            print("  MISSING:", d)
        raise SystemExit(1)

    # Build References section
    ref_lines = ["\n## References\n"]
    era_c = Counter()
    pub_c = Counter()
    for idx, d in enumerate(ordered_dois, 1):
        r = pool_by_doi[d]
        fa = clean_text(r.get('first_author', '')) or 'Unknown'
        yr = clean_text(r.get('year', ''))
        tit = clean_text(r.get('title', '')).rstrip('.')
        jrn = clean_text(r.get('journal', ''))
        era_c[r.get('period_era', '')] += 1
        pub_c[r.get('publisher', '')] += 1
        ref_lines.append(f"[{idx}] {fa} et al. {tit}. *{jrn}* ({yr}). https://doi.org/{d}\n")

    if '<!-- REFERENCES_PLACEHOLDER -->' in body:
        final_text = body.replace('<!-- REFERENCES_PLACEHOLDER -->', "\n".join(ref_lines))
    else:
        final_text = body + "\n" + "\n".join(ref_lines) + "\n"

    FINAL_MD.write_text(final_text, encoding='utf-8')
    print(f"Compiled {FINAL_MD.name}: {len(ordered_dois)} unique Crossref-verified references.")
    print("  Cited eras:", dict(sorted(era_c.items())))
    print("  Top cited publishers:", pub_c.most_common(10))

    # --- Automated Consistency Audit ---
    print("\n=== AUTOMATED CONSISTENCY AUDIT ===")
    # 1. Verify zero remaining [@doi:] tokens
    leftover = cite_pat.findall(final_text)
    print(f"1. Unresolved cite tokens: {len(leftover)}")

    # 2. Verify bijective in-text numbers vs Reference entries (strip inline math $...$ before scanning citation brackets)
    body_part, ref_part = final_text.split("## References", 1)
    body_no_math = re.sub(r'\$\$[\s\S]*?\$\$|\$[^$\n]+\$', '', body_part)
    in_text_nums = set()
    for m in re.finditer(r'\[(\d+(?:[–\-,\s]+\d+)*)\]', body_no_math):
        chunk = m.group(1)
        for seg in chunk.split(','):
            seg = seg.strip()
            if '–' in seg or '-' in seg:
                a, b = re.split(r'[–\-]', seg)
                in_text_nums.update(range(int(a), int(b) + 1))
            elif seg.isdigit():
                in_text_nums.add(int(seg))
    ref_nums = [int(m.group(1)) for m in re.finditer(r'^\[(\d+)\]\s', ref_part, re.M)]
    expected = list(range(1, len(ordered_dois) + 1))
    print(f"2. Reference numbering contiguous 1..{len(ordered_dois)}: {ref_nums == expected}")
    print(f"   In-text cited count={len(in_text_nums)} vs Ref count={len(ref_nums)} | Missing in text={sorted(set(ref_nums)-in_text_nums)} | Missing in refs={sorted(in_text_nums-set(ref_nums))}")
    print(f"   Duplicate DOIs in refs: {len(ordered_dois) - len(set(ordered_dois))}")

    # 3. Word counts (body excluding References)
    words_body = len(re.findall(r'\b\w+\b', body_part))
    print(f"3. Manuscript body word count (excl. References): {words_body:,} words")
    secs = re.split(r'(^##\s+.+$)', body_part, flags=re.M)
    for i in range(1, len(secs), 2):
        hdr = secs[i].strip()
        wc = len(re.findall(r'\b\w+\b', secs[i + 1]))
        print(f"   {hdr:65s} : {wc:5d} words")
    if SI_MD.exists():
        si_txt = SI_MD.read_text(encoding='utf-8')
        si_wc = len(re.findall(r'\b\w+\b', si_txt))
        print(f"   Supplementary Information ({SI_MD.name}): {si_wc:,} words")

    # 4. Internal ID / engineering jargon leakage check
    leak_pat = re.compile(r'\b(RT-\d{3}|v4_bulk|v3_paired|G4_device|Issue_ID|codex_track)\b')
    leaks_main = leak_pat.findall(final_text)
    leaks_si = leak_pat.findall(SI_MD.read_text(encoding='utf-8')) if SI_MD.exists() else []
    print(f"4. Internal ID leaks -> Main: {len(leaks_main)} {leaks_main[:5]} | SI: {len(leaks_si)} {leaks_si[:5]}")

    # 5. All 10 figures exist (PDF + PNG) and embedded in manuscript
    expected_figs = [
        'Fig1_Crystal_Defects_Migration_Physics',
        'Fig2_Historical_Peak_Migration',
        'Fig3_Nanostructuring_Phonon_Scattering_Overview',
        'Fig4_High_zTmax_Trap_and_Integrals',
        'Fig5_Degeneracy_Pisarenko_Bandgap',
        'Fig6_Lorenz_Inelastic_Decoupling',
        'Fig7_Data_Credibility_Audits',
        'Fig8_RT_Pullback_Mechanisms_Overview',
        'Fig9_Process_Mechanism_QualityFactor',
        'Fig10_Device_Cooling_Codesign',
    ]
    missing_files = [f for f in expected_figs if not (FIG_DIR / f"{f}.png").exists() or not (FIG_DIR / f"{f}.pdf").exists()]
    missing_embed = [f for f in expected_figs if f not in body_part]
    missing_caps = [i for i in range(1, 11) if f"**Figure {i}." not in body_part]
    print(f"5. Figure files missing: {missing_files} | Missing embeds: {missing_embed} | Missing captions: {missing_caps}")

    # 6. Key Stage 2 statistics alignment check
    body_norm = body_part.replace(r'\%', '%').replace('−', '-')
    key_numbers = [
        '377', '390', '215', '201', '159', '103', '383', '46',
        '373', '363', '325', '26/26', '-12.5', '16/16', '-12.2',
        '-0.219', '-0.107', '+0.694', '+0.829',
        '1.625', '41.2%', '48.1%', '37.5%', '0.176', '0.837',
        '81.0', '71.2', '85.7', '70.4', '65.0',
    ]
    missing_nums = [n for n in key_numbers if n not in body_norm]
    print(f"6. Key quantitative anchors missing from manuscript body: {missing_nums}")

    # 7. Print compiled ref numbers for third-party panels in Figs. 3 & 8
    panel_dois = [
        ('Fig. 3a (Poudel 2008)', '10.1126/science.1156446'),
        ('Fig. 3b (Shen 2010)', '10.1039/c0ee00012d'),
        ('Fig. 3c (Kim 2015)', '10.1126/science.aaa4166'),
        ('Fig. 3d (Suh 2015)', '10.1016/j.nanoen.2015.02.001'),
        ('Fig. 8a (Zhao 2025)', '10.1016/j.jmat.2025.101090'),
        ('Fig. 8b (Qiu 2019)', '10.1039/c9ee02044f'),
        ('Fig. 8c (Tan 2024)', '10.1002/advs.202400870'),
        ('Fig. 8d (Li 2024)', '10.1016/j.scib.2024.04.034'),
    ]
    print("\n=== COMPILED REF NUMBERS FOR FIGS. 3 & 8 ===")
    for lbl, d in panel_dois:
        print(f"  {lbl:25s} -> [{doi_to_num.get(d)}]")

if __name__ == '__main__':
    compile_manuscript()
