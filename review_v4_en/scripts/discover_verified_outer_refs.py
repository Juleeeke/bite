import json, time, requests
from pathlib import Path

ROOT = Path('/Users/juleyau/code/综述')

def search_crossref_exact(query, rows=3):
    r = requests.get('https://api.crossref.org/works',
                     params={'query.bibliographic': query, 'rows': rows,
                             'select': 'DOI,title,author,container-title,volume,issue,page,article-number,published-print,published-online,issued'},
                     timeout=15)
    if r.status_code != 200: return []
    return r.json().get('message', {}).get('items', [])

def fetch_doi(doi):
    r = requests.get(f'https://api.crossref.org/works/{doi}', timeout=15)
    if r.status_code != 200: return None
    return r.json().get('message')

# Targeted bibliographic queries for classics, 2023 BST, reviews, DFT, n-type pairing, cost/recycling, and G4 devices
bib_queries = [
    # Foundational TE
    ("foundational", "Goldsmid Douglas 1954 use of semiconductors in thermoelectric refrigeration British Journal of Applied Physics"),
    ("foundational", "Hicks Dresselhaus 1993 Effect of quantum-well structures on the thermoelectric figure of merit Physical Review B"),
    ("foundational", "DiSalvo 1999 Thermoelectric cooling and power generation Science"),
    ("foundational", "Bell 2008 Cooling heating generating power and recovering waste heat with thermoelectric systems Science"),
    ("foundational", "Heremans 2008 Enhancement of thermoelectric efficiency in PbTe by distortion of the electronic density of states Science"),
    ("foundational", "Pei Shi LaLonde Wang Chen Snyder 2011 Convergence of electronic bands for high performance bulk thermoelectrics Nature"),
    ("foundational", "Biswas He Blum Wu Hogan Seidman Dravid Kanatzidis 2012 High-performance bulk thermoelectrics with all-scale hierarchical architectures Nature"),
    ("foundational", "Kim Liu Chen Ren 2015 Relationship between thermoelectric figure of merit and energy conversion efficiency PNAS"),
    ("foundational", "Goldsmid 2014 Bismuth telluride and its alloys as materials for thermoelectric generation Materials"),
    ("foundational", "Snyder Snyder 2017 Figure of merit ZT of a thermoelectric device defined from materials properties Energy Environmental Science"),
    ("foundational", "Sootsman Chung Kanatzidis 2009 New and old concepts in thermoelectric materials Angewandte Chemie"),
    ("foundational", "He Tritt 2017 Advances in thermoelectric materials research looking back and moving forward Science"),
    # 2008-2014 melt-spinning, hot deformation & point-defect classics
    ("classic_08_14", "Xie Tang Yan Zhang Tritt 2009 Unique nanostructures and enhanced thermoelectric performance of melt-spun BiSbTe alloys Applied Physics Letters"),
    ("classic_08_14", "Xie He Kang Tang Tritt 2010 Identifying the specific nanostructures responsible for the high thermoelectric performance of (Bi,Sb)2Te3 nanocomposites Nano Letters"),
    ("classic_08_14", "Xie Tang Yan Zhang Tritt 2009 High thermoelectric performance of melt-spun BiSbTe alloys Journal of Applied Physics"),
    ("classic_08_14", "Tang Xie Li Luo Zhang 2007 Preparation and thermoelectric transport properties of high-performance p-type Bi2Te3 with layered nanostructure Applied Physics Letters"),
    ("classic_08_14", "Cao Zhao Zhu Zhao 2008 Syntheses and thermoelectric properties of Bi2Te3/Sb2Te3 bulk nanocomposites with laminated nanostructure Applied Physics Letters"),
    ("classic_08_14", "Fan Yang Chen Li 2010 High-performance p-type Bi0.4Sb1.6Te3 nanocomposites prepared by melt spinning and spark plasma sintering Advanced Materials"),
    ("classic_08_14", "Hu Zhu Liu Zhao 2014 Point defect engineering of high-performance bismuth-telluride-based thermoelectric materials Advanced Functional Materials"),
    ("classic_08_14", "Hu Wu Zhu Zhao 2015 Tuning multiscale microstructures to enhance thermoelectric performance of n-type bismuth-telluride-based solid solutions Advanced Energy Materials"),
    ("classic_08_14", "Pan Li 2016 Thermoelectric performance enhancement in n-type Bi2(TeSe)3 alloys owing to nanoscale inhomogeneity combined with a spark plasma-textured microstructure NPG Asia Materials"),
    ("classic_08_14", "Lan Minnich Chen Ren 2010 Enhancement of thermoelectric figure-of-merit by a bulk nanostructuring approach Advanced Functional Materials"),
    ("classic_08_14", "Navratil Stary Plechacek 1996 Thermoelectric properties of p-type antimony bismuth telluride alloys prepared by cold pressing Materials Research Bulletin"),
    ("classic_08_14", "Horak Cermak Koudelka 1986 Point defects in Sb2Te3 crystals doped with Cd atoms Journal of Physics and Chemistry of Solids"),
    ("classic_08_14", "Jiang Chen Bai Yao Wang 2005 Fabrication and thermoelectric performance of textured n-type Bi2(Te,Se)3 by spark plasma sintering Materials Science and Engineering B"),
    ("classic_08_14", "Li Liu Zhao 2011 High thermoelectric performance of p-type Bi0.5Sb1.5Te3 alloys prepared by mechanical alloying and spark plasma sintering"),
    ("classic_08_14", "Liu Zhang Li Yang Uher 2013 High thermoelectric performance of p-type Bi0.5Sb1.5Te3 prepared by melt spinning"),
    # Competing BST reviews (2019-2026)
    ("review_comp", "Witting Chasapis Ricci Peters Heinz Blichfeld Wood Snyder 2019 The thermoelectric properties of bismuth telluride Advanced Electronic Materials"),
    ("review_comp", "Witting Ricci Chasapis Wood Snyder 2020 The thermoelectric properties of n-type bismuth telluride bismuth selenide alloys Bi2Te3-xSex Research"),
    ("review_comp", "Cao Shi Chen 2023 Advances in bismuth telluride-based thermoelectrics"),
    ("review_comp", "Hong Chen Zou 2018 Fundamental and progress of Bi2Te3-based thermoelectric materials Chinese Physics B"),
    ("review_comp", "Mamur Bhuiyan Korkmaz Nil 2018 A review on bismuth telluride Bi2Te3 nanostructure for thermoelectric applications Renewable and Sustainable Energy Reviews"),
    ("review_comp", "Deng Su Zheng Liu Yan Tang 2022 Bi2Te3-based thermoelectric materials and devices"),
    ("review_comp", "Zhuang Pei Cai Li Sun Li 2022 Thermoelectric Bi2Te3-based materials and devices"),
    # DFT & electronic structure / defect calculations
    ("dft", "Larson 2003 Effect of spin-orbit coupling on the electronic structure of Bi2Te3 and Sb2Te3 Physical Review B"),
    ("dft", "Hashibon Elsasser 2011 First-principles density functional theory study of native point defects in Bi2Te3 Physical Review B"),
    ("dft", "West Sun Zhang Ma Zhang 2012 Native defects in second-generation topological insulators effect of spin-orbit interaction on Bi2Se3 Bi2Te3 Sb2Te3 Physical Review B"),
    ("dft", "Scanlon King Singh de la Torre McKeown Walker Baumberger 2012 Controlling bulk conductivity in topological insulators key role of anti-site defects Advanced Materials"),
    ("dft", "Zhang Liu Qi Dai Fang Zhang 2009 Topological insulators in Bi2Se3 Bi2Te3 and Sb2Te3 with a single Dirac cone on the surface Nature Physics"),
    ("dft", "Wang Cagin 2007 Electronic structure of the thermoelectric materials Bi2Te3 and Sb2Te3 from first-principles calculations Physical Review B"),
    ("dft", "Yavorsky Hinsche Mertig Zahn 2011 Electronic structure and transport anisotropy of Bi2Te3 and Sb2Te3 Physical Review B"),
    # 2023 representative BST bulk & device papers
    ("bst_2023", "Bi0.5Sb1.5Te3 thermoelectric 2023 Advanced Functional Materials"),
    ("bst_2023", "Bi0.4Sb1.6Te3 thermoelectric 2023 Acta Materialia"),
    ("bst_2023", "Bi0.5Sb1.5Te3 thermoelectric 2023 Nano Energy"),
    ("bst_2023", "BiSbTe thermoelectric 2023 Energy Environmental Science"),
    ("bst_2023", "Bi0.5Sb1.5Te3 thermoelectric 2023 Chemical Engineering Journal"),
    ("bst_2023", "Bi0.4Sb1.6Te3 thermoelectric 2023 Journal of Materiomics"),
    ("bst_2023", "BiSbTe thermoelectric 2023 Advanced Energy Materials"),
    ("bst_2023", "BiSbTe thermoelectric 2023 Nature Communications"),
    ("bst_2023", "Bi0.5Sb1.5Te3 thermoelectric 2023 Small"),
    ("bst_2023", "Bi0.4Sb1.6Te3 thermoelectric 2023 ACS Applied Materials Interfaces"),
    # n-type pairing & Mg3(Bi,Sb)2 synergy
    ("ntype_pair", "Mao Zhu Ding Liu Gamage Chen Ren 2019 High thermoelectric cooling performance of n-type Mg3Bi2-based materials Science"),
    ("ntype_pair", "Pan Qiu Wu Shi Chen 2021 Thermoelectric properties of n-type Bi2Te3-xSex"),
    ("ntype_pair", "Zhu Fu Xie Liu Zhu Zhao 2021 High-performance n-type Bi2Te3-based thermoelectric materials"),
    ("ntype_pair", "Wu Chen Zheng Liu Tang 2019 Textured n-type Bi2Te2.7Se0.3 thermoelectric"),
    ("ntype_pair", "Liu Mao Peng Zhou Gao Wang Chen Ren 2022 Maximizing the performance of n-type Mg3Bi2 based materials for room-temperature power generation and thermoelectric cooling Nature Communications"),
    ("ntype_pair", "Zhu Sun Zhang Liu Zhao 2020 Realizing high thermoelectric performance in n-type Bi2Te3"),
    # Material cost, Te scarcity & recycling
    ("cost_recycle", "LeBlanc Yee Scullin Dames Goodson 2014 Material and manufacturing cost considerations for thermoelectrics Renewable and Sustainable Energy Reviews"),
    ("cost_recycle", "Yee LeBlanc Goodson Dames 2013 Dollar per watt metrics for thermoelectric power generation Energy Environmental Science"),
    ("cost_recycle", "Amatya Ram 2012 Trend for thermoelectric materials and their earth abundance Journal of Electronic Materials"),
    ("cost_recycle", "Bustamante Gaustad 2014 Challenges in assessment of clean energy supply-chains based on byproduct minerals a case study of tellurium use in thin film photovoltaics Applied Energy"),
    ("cost_recycle", "recycling bismuth telluride thermoelectric modules recovery tellurium"),
    ("cost_recycle", "life cycle assessment bismuth telluride thermoelectric generator"),
]

results = []
seen = set()
for cat, q in bib_queries:
    items = search_crossref_exact(q, rows=2 if cat != 'bst_2023' else 3)
    for it in items:
        doi = (it.get('DOI') or '').lower().strip()
        if not doi or doi in seen: continue
        seen.add(doi)
        title = (it.get('title') or [''])[0]
        journal = (it.get('container-title') or [''])[0]
        yr = None
        for k in ('published-print', 'published-online', 'issued'):
            dp = it.get(k, {}).get('date-parts', [[]])
            if dp and dp[0] and dp[0][0]:
                yr = int(dp[0][0])
                break
        authors = []
        for a in (it.get('author') or [])[:6]:
            fam = a.get('family', '')
            giv = a.get('given', '')
            inits = ' '.join(w[0] for w in giv.replace('-', ' ').split() if w) if giv else ''
            if fam: authors.append(f'{fam} {inits}'.strip())
        results.append({
            'cat': cat, 'query': q[:45], 'doi': doi, 'year': yr,
            'authors': authors, 'title': title, 'journal': journal,
            'volume': it.get('volume', ''), 'issue': it.get('issue', ''),
            'page': it.get('page', '') or it.get('article-number', '')
        })
        if cat != 'bst_2023':
            break

out = ROOT / 'review_v4_en/data/crossref_gap_refs.json'
out.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding='utf-8')
print(f'Verified {len(results)} Crossref gap-filling candidates')
for r in results:
    a0 = r['authors'][0] if r['authors'] else '?'
    print(f"  [{r['cat']:12s}] {str(r['year']):4s} | {a0:16s} | {r['doi']:34s} | {r['journal'][:24]:24s} | {r['title'][:58]}")
