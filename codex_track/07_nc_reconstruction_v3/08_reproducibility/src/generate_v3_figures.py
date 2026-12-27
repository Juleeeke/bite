"""Diagnostic figures from the reconstructed tables."""
from pathlib import Path
import os
import tempfile
import numpy as np
import pandas as pd
cache=tempfile.TemporaryDirectory()
os.environ["MPLCONFIGDIR"]=cache.name
os.environ["XDG_CACHE_HOME"]=cache.name
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

root=Path(__file__).resolve().parents[2]
out=root/"09_revised_manuscript"/"figures"
out.mkdir(exist_ok=True,parents=True)
def read(pattern):
    path,=root.glob(pattern)
    return pd.read_csv(path)
navy,teal,rust="#17324A","#007C78","#BF542C"
plt.rcParams.update({"font.size":9,"text.color":navy,"axes.labelcolor":navy,
    "axes.spines.top":False,"axes.spines.right":False,"axes.spines.left":False,
    "axes.edgecolor":"#CBD7DA","xtick.color":navy,"ytick.color":navy,
    "axes.titleweight":"bold","axes.titlepad":14,"pdf.fonttype":42,
    "pdf.inheritcolor":False,"pdf.compression":6})
def save(fig,name):
    for fmt in ["png","pdf"]:
        fig.savefig(out/(name+"."+fmt),dpi=300,bbox_inches="tight",pad_inches=.18,
                    metadata={"CreationDate":None} if fmt=="pdf" else {})
    plt.close(fig)
def frame(a):
    a.grid(axis="x",color="#E3E9EC",lw=.7)
    a.set_axisbelow(True)
    a.tick_params(axis="y",length=0)

fig,(a,b)=plt.subplots(1,2,figsize=(11,5.1),layout="constrained",width_ratios=[1,1.15])
labels=["In scope","Paired","Endpoint available","RT arithmetic screen","Same direction","Single factor","Gain > 0%","Gain > 15%","Gain > 20%","Control ≥ 0.90","Control ≥ 1.00","Repeat or stability"]
for tag,y,c,title in [("RT",-.17,teal,"Matched RT"),("peak",.17,rust,"Own peak")]:
    v=read(f"05*/waterfall_nested_{tag}*").numerator
    bars=a.barh(np.arange(len(v))+y,v,height=.30,color=c,label=title)
    a.bar_label(bars,padding=3,fontsize=8)
a.set(yticks=range(len(labels)),yticklabels=labels,xlim=(0,65),xlabel="Studies remaining")
a.invert_yaxis()
a.legend(frameon=False,loc="lower right")
a.set_title("a    Cumulative eligibility",loc="left")
frame(a)
s=read("05*/endpoints*").set_index("subset")
for i,(key,name) in enumerate([("MatchedCohort_RT","Matched RT"),("MatchedCohort_Peak","Own peak, same papers"),("Secondary_Peak_OwnT_Tier1","Own peak, all Tier 1"),("RT_ExcludeWarnings","RT, no warnings"),("RT_ExcludeQin","RT, excluding Qin"),("RT_ExcludeAnyConflict","RT, no flagged conflicts")]):
    r=s.loc[key]
    col=rust if "Peak" in key else teal
    b.plot([r.bca_mean_ci95_lo_pct,r.bca_mean_ci95_hi_pct],[i,i],lw=2,color=col)
    b.scatter(r.geom_mean_gain_pct,i,color=col,s=40)
    b.text(-9,i-.23,f"{name}  (n = {int(r.n)})",fontsize=9)
    b.text(39,i,f"{r.geom_mean_gain_pct:+.1f}%",ha="right",va="center",color=col,weight="bold")
b.axvline(0,color=navy,ls=":",lw=.9)
b.set(xlim=(-10,40),ylim=(5.55,-.65),yticks=[],xlabel="Geometric mean zT gain (%) with 95% BCa interval")
b.set_title("b    Endpoint and exclusion sensitivity",loc="left")
frame(b)
save(fig,"Fig1_endpoints")
fig,(a,b)=plt.subplots(1,2,figsize=(10.7,4.25),layout="constrained")
d=read("04*/lorenz_den*").iloc[:7]
y=np.arange(len(d))
for i,r in d.iterrows():
    a.barh(i,r.N,color="#DCE6EB",height=.56)
    a.barh(i,r.n_robust_all_f070_100,color=teal,height=.56)
    a.text(r.N+1,i,f"{r.n_robust_all_f070_100} / {r.N}",va="center")
a.set(yticks=y,yticklabels=["Complete inputs","Reduction claimed","Reported drop ≥ 15%","SPB drop ≥ 15%","SPB + common axis","SPB + Tier 1","SPB + Tier 1 + RT"],xlim=(0,62),xlabel="Studies passing throughout f = 0.70–1.00 / eligible")
a.invert_yaxis()
a.set_title("a    Residual reduction ≥ 15%",loc="left")
frame(a)
r=read("05*/dose_mc_anal*")
b.plot(r.m_doses,r.exact_shared_ctrl_P_nonpos*100,color=teal,label="Shared control, 1/(m + 1)")
b.scatter(r.m_doses,r.mc_shared_ctrl_P_nonpos*100,color=navy,s=16,label="Simulation")
b.plot(r.m_doses,r.v2_wrong_indep_P_nonpos_05m*100,color=rust,ls="--",label="Independent ratios, 2⁻ᵐ")
b.legend(frameon=False)
b.set(xlabel="Number of treatments (m)",ylabel="Probability of no positive gain (%)",ylim=(0,54))
b.set_title("b    Selecting the best treatment under the null",loc="left")
frame(b)
save(fig,"Fig2_sensitivity")
