"""Local PDF inventory and independent calculations. Requires repository PDF directory."""
from pathlib import Path
import csv, hashlib, math, json, itertools, re
import pymupdf
out=Path(__file__).resolve().parent
root=out.parent
def records(p):
    with next(root.glob(p)).open() as f:
        return list(csv.DictReader(f))
titles={r["doi"].lower():r["title"] for r in records("06*/references*full*")}
clean=lambda x:re.sub("[^a-z0-9]","",x.lower())
inventory=[]
for r in records("02*/paired_53*"):
    path=root.parents[1]/r["pdf_rel"]
    with pymupdf.open(path) as pdf:
        first=re.sub(r"\s+","",pdf[0].get_text().lower())
        full=first if r["doi"].lower() in first else re.sub(r"\s+","", "".join(page.get_text().lower() for page in pdf))
        title=clean(titles.get(r["doi"].lower(),""))
        inventory.append(dict(paper=r["pair_id"][:4],doi=r["doi"],pages=len(pdf),
                      doi_in_pdf=r["doi"].lower() in full,title_in_pdf=bool(title and title in clean(full)),expected_pages=int(r["n_pages"]),doi_on_first_page=r["doi"].lower() in first,
                      sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
with (out/"pdf_inventory.csv").open("w") as f:
    w=csv.DictWriter(f,fieldnames=inventory[0].keys())
    w.writeheader()
    w.writerows(inventory)
pairs=records("03*/v3_primary*")
t=[r for r in pairs if r["rigor_tier"].startswith("Tier1") and r["zT_RT_ctrl"] and r["zT_RT_mod"] and
   all(295<=float(r["T_RT_"+s])<=305 for s in ["ctrl","mod"]) and abs(float(r["T_RT_ctrl"])-float(r["T_RT_mod"]))<=5]
def delta(r,key):
    return math.log(float(r[key+"_mod"])/float(r[key+"_ctrl"]))
def gain(k):
    return 100*math.expm1(sum(delta(r,k) for r in t)/len(t))
complete=[r for r in t if r["zT_avg_ctrl"] and r["zT_avg_mod"] and r["zT_max_ctrl"] and r["zT_max_mod"]]
checks={}
for x,y in itertools.combinations(["RT","peak","avg"],2):
    key=lambda k:"zT_"+("max" if k=="peak" else k)
    diffs=[delta(r,key(y))-delta(r,key(x)) for r in complete]
    ranks=sorted(map(abs,diffs))
    assert len(set(ranks))==len(ranks) and min(ranks)>0
    observed=abs(sum((ranks.index(abs(d))+1)*(1 if d>0 else -1) for d in diffs))
    scores=[abs(sum(i*v for i,v in enumerate(row,1))) for row in itertools.product([-1,1],repeat=len(diffs))]
    name=x+"_vs_"+y
    checks[name]=sum(v>=observed for v in scores)/len(scores)
    row=next(r for r in records("05*/three_metric_p*") if r["scenario"]=="T1_PrimaryReported_AuthorVals" and r["comparison"]==name)
    assert float(row["wilcoxon_p_exact_raw"])==checks[name]
report=dict(pdf_files=len(inventory),unique_hashes=len({r["sha256"] for r in inventory}),
    page_mismatch=[r["paper"] for r in inventory if r["pages"]!=r["expected_pages"]],
    doi_not_found_on_first_page=[r["paper"] for r in inventory if not r["doi_on_first_page"]],
    doi_absent=[r["paper"] for r in inventory if not r["doi_in_pdf"]],
    neither_title_nor_doi=[r["paper"] for r in inventory if not (r["doi_in_pdf"] or r["title_in_pdf"])],
    matched_ids=[r["paper_code"] for r in t],rt_gain=gain("zT_RT"),peak_same_papers=gain("zT_max"),
    triple_ids=[r["paper_code"] for r in complete],exact_signed_rank_p=checks)
(out/"crosscheck.json").write_text(json.dumps(report,indent=2))
print(report)
