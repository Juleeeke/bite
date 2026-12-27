"""Check the local review snapshot from the project root. No writes or network."""
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

import pymupdf
from openpyxl import load_workbook

out = Path('data/processed/fulltext')


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def table(name):
    return read(out / (name + '.csv'))


def check_corpus():
    rows = table('全库索引')
    assert len(rows) == 124
    assert Counter(r['组'] for r in rows) == dict(K=14, A=9, B=21, C=30, D=46, E=4)
    assert {Path(r['PDF']) for r in rows} == set(Path('data/raw/pdfs').glob('*.pdf'))
    for key in ['ID', 'DOI', '笔记', 'Zotero', 'SHA256']:
        assert len(set(r[key].casefold() for r in rows)) == len(rows), key
    for r in rows:
        assert len(r) == 20 and all(r.values()) and r['状态'] == 'in_review', r['ID']
        pdf = Path(r['PDF'])
        assert hashlib.sha256(pdf.read_bytes()).hexdigest() == r['SHA256'], pdf
        with pymupdf.open(pdf) as doc:
            assert len(doc) == int(r['页数']), pdf
        body = Path(r['笔记']).read_text()
        assert r['DOI'].lower() in body.lower() and r['Zotero'] in body, pdf
        refs = re.findall(r'(?<![A-Za-z])p(\d+)(?:[–-](\d+))?', body)
        assert refs and all(0 < int(a) <= int(b or a) <= int(r['页数']) for a, b in refs), (pdf, refs)
    paths = [Path(r['笔记']) for r in rows] + [Path('docs') / (stem+'.md') for stem in (
        '全库精读', '全库证据与写作决策', '核心14篇复核', '综述结构与推进', '方法与方向输运试写', '热导温区与器件试写')]
    links = 0
    for path in paths:
        for match in re.finditer(r'\]\((?:<([^>]+)>|([^)]+))\)', path.read_text()):
            u = unquote(match[1] or match[2])
            if ':' not in u:
                assert (path.parent / u).exists(), (path, u)
                links += 1
    print(len(rows), 'PDFs and notes,', sum(int(r['页数']) for r in rows), 'pages,', links, 'local links')
    return rows


def check_book(rows):
    wb = load_workbook(out / '全库精读.xlsx')
    doi = {r['ID']: r['DOI'] for r in rows}
    assert len(wb.sheetnames) == 24 and wb['精读'].max_row == 125
    for i, r in enumerate(rows, 2):
        for col, key in zip('LMN', ['笔记','PDF','Zotero']):
            target = wb['精读'][f'{col}{i}'].hyperlink.target
            assert target == ('' if key == 'Zotero' else '../../../') + r[key]
    assert len(table('引用复核清单')) == wb['引用复核清单'].max_row - 1 == 28
    count = 0
    for path in sorted(out.glob('[0-9]*_*.csv')):
        sheet = wb[path.stem]
        source = read(path)
        assert sheet.max_row == len(source) + 1
        count += len(source)
        header, *data = sheet.values
        assert len(header) == len(set(header)), path
        for row, raw in zip(data, source):
            vals = dict(zip(header, row))
            pid = str(vals['项目ID']).zfill(3)
            assert vals['DOI'] == doi[pid] and vals['状态'] == 'in_review', path
            for col, value in raw.items():
                if path.stem.startswith('004_') and col == '状态':
                    col = '试样状态'
                cell = vals[col]
                if isinstance(cell, (int, float)):
                    assert abs(cell - float(value)) < 1e-8, (path, col, cell)
                else:
                    assert (cell or '') == value, (path, col, cell)
    assert count == 193
    core = read(out.parent / 'core14/输运.csv')
    assert {r['编号'] for r in core if r['算术']=='有差异'} == {'261-02','248-06','008-08'}
    second = read(out.parent / 'core14/三项回查.csv')
    assert len(second) == 5 and [r['编号'] for r in second[:2]] == ['261-02', '248-06']
    assert all(float(r['相对差 %']) > 5 for r in second[:2])
    k, pf, zt = [float(r['复算']) for r in second[2:]]
    assert abs(pf * .35 / k - zt) < 2e-6
    assert abs(100 * (zt / float(second[-1]['基准']) - 1) - 3.25) < .01
    print(len(wb.sheetnames), 'sheets,', count, 'numeric/comparison rows, 28 review entries, 3 core discrepancies')
    return doi


def check_results(doi):
    primary = table('300_原表复算')
    values = {}
    for r in primary:
        t = float(r['温度 ℃']) + 273.15
        pf = float(r['S μV/K'])**2 * float(r['σ S/cm']) * 1e-7
        zt = pf * 1e-3 * t / float(r['κ总 W/(m·K)'])
        assert abs(pf - float(r['复算PF'])) < 1e-6
        assert abs(zt - float(r['复算zT'])) < 1e-6
        values[r['路线']+'-'+r['轴'], r['温度 ℃']] = float(r['原zT'])
    ratios = table('300_方向与工艺')
    assert len(values) == len(ratios) == 28
    for r in ratios:
        ratio = values[r['分子'], r['温度 ℃']] / values[r['分母'], r['温度 ℃']]
        assert abs(100*(ratio-1) - float(r['zT变化%'])) < .00051
    qu = table('211_基线')
    for r in qu:
        for base, key in zip(qu[:2], ('平均对商用增幅 (%)','平均对球磨空白增幅 (%)')):
            gain = float(r['303–483 K平均zT']) / float(base['303–483 K平均zT']) - 1
            assert abs(100*gain - float(r[key])) < .00051
    changes = [int(r['后峰温 K'])-int(r['前峰温 K']) for r in table('298_峰温审计')]
    assert (len(changes),sum(d>0 for d in changes),sum(d<0 for d in changes)) == (31,15,7)
    refs = table('298_引文回查')
    assert len(refs)==7 and len(set(r['候选DOI'] for r in refs))==6
    for r in refs:
        assert doi[r['候选项目ID'].zfill(3)].lower()==r['候选DOI'].lower()
    for r in table('202_组件'):
        assert float(r['热端 K'])-float(r['温差 K'])==float(r['按差推冷端 K'])
    print('Checked 300 PF/zT and contrasts, 211 baselines, 298 peak shifts and references, 202 temperatures')


if __name__ == '__main__':
    check_results(check_book(check_corpus()))
