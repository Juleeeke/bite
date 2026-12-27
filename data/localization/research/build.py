import json,csv,sqlite3,re,collections
from pathlib import Path
from openpyxl import load_workbook
out=Path('data/localization/research')
db=sqlite3.connect("file:data/processed/bst_thermoelectric.db?mode=ro",uri=True)
db.row_factory=sqlite3.Row
pages=json.loads((out/'pages.json').read_text())
keys=json.load(open('data/localization/keys.json'))
bytopic={
'同向输运与各向异性':[8,24,147,261,196,137],
'过量 Te、位错与热导分解':[14,157,167,168,176,180,252],
'工艺、致密化与微观结构':[4,11,20,22,25,40,77,100,121,159,185,195,238,243,245,248,259,282,286],
'第二相与界面输运':[1,7,9,129,132,134,161,179,183,202,205,214,218,222,231,250,253,287,291,295],
'组分、掺杂与载流子调控':[135,144,187,198,211,225,278],
'薄膜与柔性体系，独立分层':[5,6,12,48,55,58,105,111,128,145,162,164,174,199,204,210,212,215,219,223,227,236,262,265,276,284,289,292,294],
'压力条件特殊，单列':[241,251],
'器件、接触及工程背景':[13,16,182,191,232,273],
'理论、既有综述与基准研究':[19,201,281,298,299,300],
'异质基体或版本冲突，暂缓':[60,242]}
topic={i:t for t,ids in bytopic.items() for i in ids}
core=[147,261,8,14,24,167,176,205,196,168,157,252,159,248]
exceptions={14:'共页，上篇末尾及下篇开头已过滤，目标 DOI 在第6页',24:'共页，前文及后文已过滤，目标 DOI 在第5页',19:'预印本，引用前核期刊版',222:'预印本，引用前核期刊版',199:'作者版本有占位 DOI，按题名映射，须复核版本',182:'原文字体编码异常，按题名映射，须复核版本',121:'扫描件，无可提取文本，需读图',242:'项目 DOI 末位 454，文件为 455，隔离待核',60:'PbTe 与 BiSbTe 异质体系，核实基体和载流子类型'}
mc=collections.Counter(r[0] for r in db.execute("select paper_id from measurements"))
screen=[]
for r in db.execute('select * from papers where pdf_path is not null'):
 i=r['paper_id']
 level='核心' if i in core else '暂缓' if i in (60,242,121) else '背景' if i in (13,16,182,191,232,273,19,201,281,298,299,300) else '辅助'
 path=Path(r['pdf_path'])
 groups=[Path('data/interim/pdf_extraction'),out/'batch2',out/'batch2/DOI待核']
 base=next(p for p in groups if (p/(path.stem+'_evidence.json')).exists())
 d=json.loads((base/(path.stem+'_evidence.json')).read_text())
 assert (d['doi']==r['doi'])==(i!=242),i
 xlsx=base/(path.stem+'_review_sheet.xlsx')
 b=load_workbook(xlsx,read_only=True)
 assert 'Measurements_Review' in b.sheetnames
 b.close()
 pp=pages[str(i)]
 hits=[str(k+1) for k,t in enumerate(pp) if re.search(r'perpendicular|parallel to|pressing direction|in.plane|cross.plane|垂直|平行',t,re.I)]
 screen.append([level,topic[i],i,r['first_author'],r['pub_year'],r['title'],r['doi'],len(pp),','.join(hits),len(d['property_snippets']),mc[i],exceptions.get(i,''),r['pdf_path'],str(xlsx),'zotero://select/library/items/'+keys[r['doi']]])
print(collections.Counter(r[0] for r in screen))
with (out/'104篇全文初筛.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['阅读顺序','研究主题','ID','第一作者','题录年份','题名','DOI','页数','方向关键词页（机器定位）','候选片段数','待复核测量数','版本提示','项目内PDF','复核表','Zotero'])
 w.writerows(sorted(screen,key=lambda r:(['核心','辅助','背景','暂缓'].index(r[0]),r[1],r[2])))
checks={r['measurement_id']:r for r in json.load(open(out/'physics.json'))['row_results']}
actions={
176:'300 K、303 K、峰值及热导率最小值拆分。按图4a、6a、6b重读同温值',
167:'将 1.25 标为模型估算，另录 Ref、MS 的范围，禁止当作两份独立实测',
174:'区分面内估算和跨面测量。面内总热导率不能列为直接测量',
134:'325–375 K 区间峰值不能直接指定为 350 K。补查图中点位',
159:'恢复多样品的峰值范围，逐样品核对图1g、2f',
251:'按静水压力分层，不能并入同一点常压基准',
205:'核查比例基准，补录 x=2%，区分 300 K 和 373 K，复合组与基体单列',
8:'图4、5按方向配对，剔除图5D中示范错误混算的符号',
7:'分开淬火与熔体旋甩，逐样品确认测量方向和是否析出第二相',
245:'分开力学与输运试验温度，核定孪晶组对照及载荷',
162:'薄膜独立，核对膜层和基底以及面内方向',
198:'核查面内晶向、组分与测温点，避免迁移率和功率因子错配',
291:'补核测试方向与力学载荷，核对表中原始单位',
282:'核对热处理时长、方向和温度，峰温不同的样品不得直接比较'}
with (out/'81条测量复核.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['记录','ID','DOI','样品','类型','温度K（原库）','方向','页码','图表','原录zT','复算zT','相对偏差%','可交叉检查','程序状态','人工状态','复核动作','警告或冲突'])
 for r in db.execute("""select m.*,s.sample_label_in_paper from measurements m join samples s using(sample_id) order by case m.physics_check_status when 'fail' then 0 when 'warning' then 1 else 2 end, m.paper_id,m.measurement_id"""):
  check=checks[r['measurement_id']]
  der=check['derived']
  assert check['physics_check_status']==r['physics_check_status'] and r['verification_status']=='in_review'
  status='缺少复算输入' if der['zt_calc'] is None else '缺少报告值' if der['zt_rel_diff'] is None else '仅算术可比'
  if r['measurement_type']!='thermoelectric_transport':status='非输运zT记录'
  w.writerow([r['measurement_id'],r['paper_id'],r['doi'],r['sample_label_in_paper'],r['measurement_type'],r['temperature_k'],r['test_direction'],r['source_page'],r['source_figure_or_table'],r['zt_reported'],der['zt_calc'],None if der['zt_rel_diff'] is None else round(100*der['zt_rel_diff'],2),status,r['physics_check_status'],r['verification_status'],actions[r['paper_id']], ' | '.join(check['fails']+check['warnings'])])
