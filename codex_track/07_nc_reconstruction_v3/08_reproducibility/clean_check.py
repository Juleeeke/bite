"""Copy declared inputs and code only. Verify all generated analytical outputs."""
from pathlib import Path
import tempfile, shutil, subprocess, hashlib, csv, sys, json
from importlib.metadata import version
root=Path(__file__).resolve().parents[1]
rep=Path(__file__).parent.resolve()
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
with tempfile.TemporaryDirectory() as tmp:
    target=Path(tmp)/"review"
    inputs=list(csv.DictReader((rep/"01_data_source_manifest.csv").open()))
    for rec in inputs:
        rel=Path(rec["rel_path"])
        assert not rel.is_absolute() and ".." not in rel.parts
        assert digest(root/rel)==rec["sha256"]
        (target/rel).parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(root/rel,target/rel)
    for f in rep.rglob("*.py"):
        path=target/f.relative_to(root)
        path.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(f,path)
    run=subprocess.run([sys.executable,str(target/rep.name/"reproduce_all.py"),"--with-figures","--run-tests"],cwd=tmp,check=True,text=True,stdout=subprocess.PIPE)
    outputs={}
    for f in sorted(target.rglob("*")):
        rel=f.relative_to(target)
        if rel.parts[0][:2] in {"03","04","05","07","08","09"} and f.suffix in {".csv",".db",".json",".png",".pdf"}:
            assert digest(f)==digest(root/rel),str(rel)
            outputs[str(rel)]=digest(f)
    assert len(outputs)>30
    report=dict(python=sys.version.split()[0],packages={k:version(k) for k in ["numpy","scipy","pandas","matplotlib","pytest"]},
        input_count=len(inputs),test_result=next(s.strip("= ") for s in run.stdout.splitlines() if " passed in " in s),
        identical_count=len(outputs),sha256=outputs)
    (next(root.glob("10_*"))/"clean_rebuild.json").write_text(json.dumps(report,indent=2))
    print(report["test_result"],len(outputs),"byte-identical outputs")
