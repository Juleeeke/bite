import hashlib
import json
import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]

def read(pattern):
    path, = ROOT.glob(pattern)
    return pd.read_csv(path)

def test_inputs():
    for row in read("08*/01*csv").itertuples():
        path = (ROOT / row.rel_path).resolve()
        assert path.is_relative_to(ROOT)
        assert hashlib.sha256(path.read_bytes()).hexdigest() == row.sha256
        assert row.n_records == len(json.loads(path.read_text()) if path.suffix==".json" else pd.read_csv(path))
    m = read("02*/paired_53*").set_index("paper_id")
    d = read("03*/v3_primary*").set_index("paper_id")
    assert (m.doi.str.lower().sort_index()==d.doi.str.lower().sort_index()).all()

def test_database():
    with sqlite3.connect(next(ROOT.glob("03*/*.db")).as_uri()+"?mode=ro",uri=True) as db:
        assert db.execute("pragma integrity_check").fetchone()[0]=="ok"
        for table, count in [("primary_master",53),("paired_master",68),("paired_endpoints",136),("cell_level_provenance",53*2*13)]:
            assert db.execute(f"select count(*) from {table}").fetchone()[0]==count
    cells=read("03*/v3_cell*")
    assert not cells.duplicated(["pair_id","role","property"]).any()
    assert set(cells.loc[cells.verification_status=="unresolved_conflict","cell_id"])==set(read("03*/conflict*").cell_id)
    e=read("03*/v3_paired_end*")
    assert e.measurement_id.is_unique
    assert e.groupby("pair_id").role.nunique().eq(2).all()
    assert e.groupby("sample_id")[["T_RT_K","zT_RT","zT_max","lorenz_val_1e8","therm_direction","S_RT_uV_K"]].nunique(dropna=False).le(1).all().all()
    assert e.loc[e.audit_source_batch.str.startswith("secondary"),["zT_avg","lorenz_val_1e8","p_H_1e19"]].isna().all().all()

@pytest.mark.parametrize("name",["RT","peak"])
def test_nested(name):
    wf=read(f"05*/waterfall_nested_{name}*").fillna("")
    prev=set()
    for r in wf.itertuples():
        ids=set(filter(None,r.included_paper_ids.split(";")))
        assert len(ids)==r.numerator
        if r.step_order:
            assert ids<=prev and prev-ids==set(filter(None,r.excluded_paper_ids.split(";")))
            assert len(prev)==r.denominator_prev
        prev=ids
    grid=read("05*/threshold*")
    row=grid[grid.endpoint.str.lower().str.startswith(name.lower()) & grid.gain_threshold_pct.eq(20) & grid.ctrl_baseline_cutoff.eq(1)].iloc[0]
    assert row.strict_pass_n==wf.iloc[-2].numerator

def test_estimands():
    d=read("03*/v3_primary*").set_index("paper_code")
    assert d.loc["P222","rigor_tier"].startswith("Tier3")
    assert pd.isna(d.loc["P167","zT_max_ctrl"])
    t=d[d.rigor_tier.str.startswith("Tier1")]
    t=t[t.T_RT_ctrl.between(295,305)&t.T_RT_mod.between(295,305)&((t.T_RT_ctrl-t.T_RT_mod).abs()<=5)&t.zT_RT_mod.notna()&t.zT_RT_ctrl.notna()]
    assert not set(t.index)&{"P097","P099","P167","P038","P295"}
    row=read("05*/endpoints*").set_index("subset").loc["Primary_RT_295_305K_Tier1"]
    assert len(t)==row.n
    assert row.geom_mean_gain_pct==pytest.approx(100*((t.zT_RT_mod/t.zT_RT_ctrl).prod()**(1/len(t))-1))
    assert read("05*/equal*").exact_identity_holds.all()

def test_integrals():
    d=read("05*/curve*")
    assert d.mean_zT.tolist()==pytest.approx([.87240909,.89506591,.7122,1.16800625])
    assert d.anchor.notna().sum()==1
    assert d.groupby("panel")[["start_K","end_K"]].nunique().eq(1).all().all()

def test_lorenz():
    d=read("04*/lorenz_scenario_D*").merge(read("03*/v3_primary*"),on="pair_id")
    for side in ["ctrl","mod"]:
        k=d["kt_"+side]-1e-6*d.f_common*d["L_spb_"+side+"_1e8"]*d["sigma_"+side]*d["T_RT_"+side]
        np.testing.assert_allclose(k,d["kres_"+side],atol=1e-9)
    assert not (d.drop_ge_15 & ~d.admissible).any()

def test_mechanisms():
    d=read("07*/paper*")
    cols=[k for k in d if k.startswith("C") and not any(x in k for x in ["alt_peak","detail","alternative"])]
    assert len(cols)==9 and d.paper_id.nunique()==53
    assert d[cols].sum(axis=1).eq(d.criteria_met_of_9).all()
    assert d.loc[d.joint_all9_plus_RT_gt15,cols].all().all()
    m=read("07*/mechanism*")
    assert m.v3_evidence_grade.str.startswith("Grade_A").eq(m.n_joint_all9_RT_gt15>=2).all()

def test_shared_control():
    d=read("05*/dose_mc_anal*")
    np.testing.assert_allclose(d.exact_shared_ctrl_P_nonpos,1/(d.m_doses+1))
    assert d.abs_error_vs_exact.max()<.015
    r=read("03*/dose_count*")
    assert set(r.taxonomy_m)<=set(d.m_doses)
    assert abs(read("05*/dose_mc_emp*").iloc[0].expected_nonpos_studies_mean-r.null_P_nonpositive.sum())<.2

def test_missing_peak_temperature():
    d=read("03*/v3_primary*")
    assert d.loc[d.delta_T_max_K.isna(),"peak_T_gap_gt_5K"].isna().all()
    valid=d.rigor_tier.str.startswith("Tier1") & d.has_valid_peak_pair & d.delta_T_max_K.abs().le(5)
    assert valid.sum()==read("05*/endpoints*").set_index("subset").loc["Secondary_Peak_GapLe5K_Tier1","n"]

def test_asymmetric_boundary():
    g=read("04*/lorenz_scenario_E*")
    assert g.domain.str.endswith("_extreme").eq((g.f_ctrl-g.f_mod).abs().round(8)>0.20).all()
