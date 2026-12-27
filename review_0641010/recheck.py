"""独立复算本地提交 0641010。默认只读，--export 写出审阅目录下的明细和图。"""
from io import BytesIO
from pathlib import Path
import argparse
import re
import subprocess

import numpy as np
import pandas as pd
from scipy.stats import rankdata, spearmanr

HERE = Path(__file__).resolve().parent
REV = "0641010176e1e409fc8adf92a2449cb642176b53"
STRICT = "严格同轴匹配"
T, Z, RT, H = "T_max_K", "zT_max", "zT_300K", "carrier_conc_300K"
A, B = "zT_avg_300_350K", "zT_avg_300_450K"


def source(relative):
    return subprocess.check_output(
        ["git", "show", REV + ":review_rt_migration/" + relative], cwd=HERE
    )


def read(name):
    return pd.read_csv(BytesIO(source("data/" + name + ".csv")))


def rho(df, x=T, y=RT):
    pair = df.dropna(subset=[x, y])
    value, prob = spearmanr(pair[x], pair[y])
    print(f"{x} × {y}   n={len(pair)}  DOI={pair.doi.nunique()}  ρ={value:.4f}  p={prob:.5g}")


def bootstrap(df, x=T, y=RT):
    """有放回抽 DOI，整篇保留，原始行加权。分位区间仅评估簇内非独立性的影响。"""
    v = [g[[x, y]].to_numpy() for _, g in df.dropna(subset=[x, y]).groupby("doi", sort=False)]
    sample = np.random.RandomState(1203).randint(0, len(v), size=(5000, len(v)))
    values = []
    for ids in sample:
        ranked = rankdata(np.vstack([v[i] for i in ids]), axis=0)
        values.append(np.corrcoef(ranked.T)[0, 1])
    print("整篇重抽 5000 次，95% 分位区间", np.quantile(values, [.025, .975]))


def pairs(core):
    fields = [T, Z, RT, "ctrl_T_max_K", "ctrl_zT_max", "ctrl_zT_300K"]
    g = core.dropna(subset=fields).copy()
    g["shift_K"] = g[T] - g.ctrl_T_max_K
    assert np.allclose(g.shift_K, g.delta_T_max_K, atol=.051)
    g["RT_gain_pct"] = (g[RT] / g.ctrl_zT_300K - 1) * 100
    g["peak_gain_pct"] = (g[Z] / g.ctrl_zT_max - 1) * 100
    g["RT_minus_peak_pp"] = g.RT_gain_pct - g.peak_gain_pct
    g["shift_group"] = np.select([g.shift_K >= 10, g.shift_K <= -10], ["右移", "左移"], default="小于10 K")
    print("全配对", len(g), "DOI", g.doi.nunique())
    strict = g.anisotropy_tier.eq(STRICT)
    near = g.T_rt_K.between(295, 305)
    print("全部近室温提高",g.RT_gain_pct.gt(0).sum())
    for label, mask in [
        ("右移", g.shift_K >= 10), ("左移", g.shift_K <= -10),
        ("中间组", g.shift_K.abs() < 10),
        ("排除对照近室温已达峰", (g.shift_K >= 10) & (g.ctrl_zT_max != g.ctrl_zT_300K)),
        ("恰好300K右移", (g.shift_K >= 10) & g.T_rt_K.eq(300)),
        ("同轴右移", (g.shift_K >= 10) & strict),
        ("近室温右移", (g.shift_K >= 10) & near),
        ("同轴且近室温右移", (g.shift_K >= 10) & strict & near),
        ("更大右移", g.shift_K >= 25), ("右移至少50 K", g.shift_K >= 50),
    ]:
        k = g[mask]
        rt, pk = k.RT_gain_pct, k.peak_gain_pct
        print(label, len(k), "DOI", k.doi.nunique(), "近室温升/平/降", (rt>0).sum(), (rt==0).sum(), (rt<0).sum(),
              "峰升近室温降", ((pk>0) & (rt<0)).sum(), "近室温增幅小于峰值增幅", (rt<pk).sum(),
              "中位数 近室温%、峰值%、差值百分点", np.round([rt.median(), pk.median(), (rt-pk).median()], 3))
    return g


def rank_check():
    curves = read("curve_window_integrals")
    points = read("zt_temperature_curves")
    print("读图点数", len(points), points.source_method.str.startswith("visual_pdf").sum())
    print("曲线", len(curves), curves.doi.nunique(), "篇，250–320 K 有数据的行")
    print(curves.loc[curves.zT_avg_250_320K.notna(), ["study", "sample_role", "zT_avg_250_320K"]])
    print("完整覆盖 220–300 K", ((curves.T_start_K<=220) & (curves.T_end_K>=300)).sum())
    # 独立从逐点表复算每条曲线现有的 300–350 K 均值，沿用原文裁切规则。
    for row in curves.dropna(subset=[A]).itertuples():
        q = points[(points.doi==row.doi) & (points.sample_label==row.sample_label)].sort_values("T_K")
        a, b = max(300, q.T_K.min()), min(350, q.T_K.max())
        grid = np.r_[a, q.T_K[(q.T_K>a) & (q.T_K<b)], b]
        area = np.trapezoid(np.interp(grid, q.T_K, q.zT), grid)
        assert abs(area/(b-a) - getattr(row, A)) <= .000051
    raw = curves[curves.sample_role.eq("mod")].dropna(subset=[A,B])
    print("按脚本 14 入选", len(raw))
    m = raw[~(raw.study.eq("Zhou 2025") & raw.sample_label.str.contains("SGF-RM"))]
    for k in [m, m[m.study!="Chul-hee Lee 2022"], m[(m.T_start_K<=300) & (m.T_end_K>=450)]]:
        rho(k, Z, A)
        x, y = k[Z].to_numpy(), k[A].to_numpy()
        prod = np.triu((x[:,None]-x)*(y[:,None]-y), 1)
        print("反转、非并列比较、前五重合", (prod<0).sum(), (prod!=0).sum(),
              len(set(k.nlargest(5,Z).index) & set(k.nlargest(5,A).index)))


def audit_transport(raw):
    phys = read("bst_physics_recalculated")
    assert raw.record_id.equals(phys.record_id)
    g = phys[phys.in_high_conf_core].dropna(subset=["paired_kres_drop_SPB"])
    base = g.paired_kres_drop_SPB.eq(True)
    robust = g.paired_kres_drop_all_asym_f.eq(True)
    print("配对、弹性下降、共同稳健、独立稳健、原下降中失稳", len(g), base.sum(),
          g.paired_kres_drop_all_common_f.eq(True).sum(), robust.sum(), (base & ~robust).sum())
    print(g.loc[g.kappa_res_SPB_WmK<=0, ["record_id","kappa_res_SPB_WmK","ctrl_kappa_res_SPB_WmK"]])
    # 对照未单列温度，沿用同一行的测温，仅作筛查。
    c = raw.loc[g.index]
    pred = (c.ctrl_S_300K_uVK*1e-6)**2*c.ctrl_sigma_300K_Scm*100*c.T_rt_K/c.ctrl_kappa_300K_WmK
    err = 100*(pred/c.ctrl_zT_300K-1)
    print("对照闭合异常或缺数", pd.DataFrame({"ID": c.record_id, "预测": pred, "误差%":err})[~err.abs().le(5)])
    valid = c.anisotropy_tier.eq(STRICT) & c.closure_status.eq("PASS_<=5%") & err.abs().le(5)
    print("同轴双侧闭合、独立稳健", valid.sum(), (valid & robust).sum())


def audit_device():
    dev = read("device_cooling_validation")
    d = dev[dev.T_h_K.between(298,303)]
    print("近室温测试、DOI、n腿套用统一区间、保留率范围", len(d), d.doi.nunique(),
          d.n_leg_source.str.startswith("commercial_nBTS").sum(),
          d.derating_ratio_lo_bound_pct.min(), d.derating_ratio_hi_bound_pct.max())
    for zp, zn in [(1.72, .80)]:
        for z in [((np.sqrt(zp)+np.sqrt(zn))/2)**2, 4/(1/np.sqrt(zp)+1/np.sqrt(zn))**2]:
            dt = 300*(1-1/np.sqrt(1+z))
            print("Kim 2015 情景，耦合 zT、理想温差、保留率%", np.round([z,dt,8100/dt], 4))
    sim = read("cooling_counterfactual_simulation")
    z = ((np.sqrt(sim.zT_RT)+np.sqrt(sim.zT_n))/2)**2
    pred = 0.8*300*(1-1/np.sqrt(1+z))
    assert np.allclose(pred, sim.dT_practical_est_80pct_K, atol=.0051)
    print("完全不输入峰温即可复现的情景", len(pred))
    case = sim.loc[sim.zT_n.eq(.80)].set_index("sample").dT_practical_est_80pct_K
    print("商用 n 腿，原表温差与相对 Bano 的差", pd.DataFrame({"估算":case, "减Bano":case-case.loc[case.index.str.startswith("Bano")].item()}))


def main(export):
    d = read("bst_zt_peak_migration_db")
    pool = read("literature_pool_verified")
    ms = source("manuscript/BST_RT_Migration_Review_EN.md").decode()
    refs = {x.strip().lower() for x in re.findall(r"https://doi.org/(\S+)", ms)}
    missing = d[~d.doi.str.lower().isin(refs)]
    print("文献池及分组", pool.doi.nunique(), pool.material_type.value_counts().to_dict())
    print("参考文献、未列入的定量 DOI、对应行、核心行", len(refs),missing.doi.nunique(),len(missing),missing.in_high_conf_core.sum())
    print("仅摘要或二手的出版商", d[d.data_source_type.str.contains("摘要")].publisher.value_counts())
    print(pd.crosstab(d.closure_status, d.in_high_conf_core), d.data_source_type.value_counts())
    pb = d[d.material_type.eq("p-BST 主表")]
    core = pb[pb.in_high_conf_core].copy()
    core["R_RT"] = core.zT_rt_to_max_ratio
    strict = core[core.anisotropy_tier.eq(STRICT)]
    for label, sample in [("全库",d), ("p型",pb), ("p型核心",core), ("同轴",strict),
                          ("核心且标记非左删失",core[core.left_boundary_censored.eq(False)])]:
        u = sample.dropna(subset=[T])
        print(label, len(u), "已标左删失", u.left_boundary_censored.eq(True).sum(),
              "未知标记", u.left_boundary_censored.isna().sum())
        print(u.groupby("period_era").agg(n=(T,"count"), doi=("doi","nunique"), median_K=(T,"median")))
    low = pb[pb[T]<=310]
    print("≤310 K、标左删、缺起点、可由起点复核",len(low),low.left_boundary_censored.eq(True).sum(),
          low.T_start_K.isna().sum(),((low.T_start_K>=295)&(low[T]<=low.T_start_K+3)).sum())
    print("2000–2007 Hall",core[core.period_era.eq("2000-2007")].dropna(subset=[H])[["doi",H]])
    print("有峰温和近室温的实际测温", core.dropna(subset=[T,RT]).T_rt_K.value_counts())
    for tab in [core, strict, strict[strict.closure_status.eq("PASS_<=5%")],
                core.dropna(subset=[T,RT]).groupby("doi",as_index=False)[[T,RT]].median(),
                core[~core.record_id.isin(["RT-090","RT-124"])]]:
        rho(tab)
    bootstrap(core)
    for tab in (core,strict):
        rho(tab,T,"R_RT")
        rho(tab,T,"S_300K_uVK")
        hall = tab.dropna(subset=[H,"ctrl_carrier_conc_300K",T,"ctrl_T_max_K"]).copy()
        hall["log_ratio"] = np.log(hall[H]/hall.ctrl_carrier_conc_300K)
        hall["shift"] = hall[T]-hall.ctrl_T_max_K
        rho(hall,"log_ratio","shift")
    u = core.dropna(subset=[T,H])
    h = u[u[H].between(1.5,2.8)]
    print("图5a Hall 样本、缺 S、窗内数、峰温范围、命中",len(u),u.S_300K_uVK.isna().sum(),
          len(h),h[T].min(),h[T].max(),h[T].between(295,325).sum())
    print("目标峰温样本、其中 Hall",core[T].between(295,325).sum(),sorted(u.loc[u[T].between(295,325),H]))
    print("表4双窗", u[u[H].between(1.8,2.8)&u.S_300K_uVK.between(210,240)][["record_id",T]])
    left = core[core.migration_quadrant.eq("室温左移增效型")]
    print("左移组、配对数", len(left),left.delta_T_max_K.count(),left.groupby("period_era")[H].agg(["size","count","median"]))
    hot = core[core.process_family.str.startswith("Hot")]
    for v in [hot,hot[~hot.record_id.isin(["RT-125","RT-168","RT-177","RT-183"])]]:
        print("热变形", v[[T,RT]].agg(["count","median"]))
    g = pairs(core)
    rank_check()
    audit_transport(d)
    audit_device()
    if export:
        cols = ["record_id","doi","first_author","year","sample_label","ctrl_label","anisotropy_tier","T_rt_K",
                T,"ctrl_T_max_K","shift_K","shift_group",RT,"ctrl_zT_300K",Z,"ctrl_zT_max",
                "RT_gain_pct","peak_gain_pct","RT_minus_peak_pp","closure_status","left_boundary_censored"]
        g[cols].sort_values("shift_K",ascending=False).to_csv(
            HERE/"配对复算.csv",index=False,encoding="utf-8-sig",float_format="%.5g")
        # 各列仅表示复核理由，不能当作判定数据错误或排除样品的标签。
        checks = d[["record_id","doi","first_author","year","material_type","sample_label",
                    "ctrl_label","data_source_type","anisotropy_tier","closure_status","in_high_conf_core",
                    "T_rt_K",RT,T,"ctrl_T_max_K",H,"S_300K_uVK","T_start_K","left_boundary_censored"]].copy()
        checks.insert(1,"主表行号",d.index+2)
        checks["主文参考文献未收录"] = d.index.isin(missing.index)
        checks["进入图5a推荐浓度窗"] = d.index.isin(h.index)
        checks["有峰温但缺起测温度"] = d[T].notna() & d.T_start_K.isna()
        checks["配对复算分组"] = g.shift_group
        checks.loc[g.shift_K.abs().lt(10).reindex(d.index,fill_value=False),"配对复算分组"] = "绝对温差小于10 K"
        checks["对照近室温值等于峰值"] = g.ctrl_zT_300K.eq(g.ctrl_zT_max)
        manual = {
            "031":"Shen 热电测量方向不同，核对严格同轴标签", "066":"按同一测温复算对照，闭合偏差超过5%",
            "070":"Qiu 核对退火前后织构因子及宏、微器件的n腿制法",
            "073":"回看原图2F的摄氏坐标和最高点，重判323 K内峰",
            "080":"核对313 K的图例、数值来源及情景输入",
            "090":"固定300 K扫压力，撤回温度峰判定", "116":"图8c，峰温升高，迁移率略降",
            "123":"Jin 器件表混用对照峰温和不同的成分", "124":"缺少zT温扫，核对对照与峰温",
            "133":"两侧残余热导为负，检查对照闭合", "134":"图8a，复核对照边界及原图许可",
            "138":"核对BST-1两版曲线及对照闭合", "145":"p型A轴混入n型电导率，重读表1、2",
            "166":"早期唯一连续曲线，核对Z换算、主表峰温及积分表",
            "182":"图3d，分开纳米片和铸锭球磨路线", "213":"分开未掺杂与未变形对照，核查器件表纳排",
        }
        for key in ("125","168","177","183"):
            manual[key]="复核是否属于热变形工艺"
        for key in ("143","144","146"):
            manual[key]="Kumari 同一论文多轴多类型，核对对照电导率"
        checks["定向复核建议（空白不表示已通过）"] = d.record_id.map({"RT-"+k:v for k,v in manual.items()})
        checks.loc[d.doi.str.lower().eq("10.1002/advs.202200432"),"定向复核建议（空白不表示已通过）"]="Qin 复读原图4f对照峰及曲线，核对闭合偏差"
        checks.to_csv(HERE/"主表逐行复核清单.csv",index=False,encoding="utf-8-sig")
        from pairsplot import plot_pairs
        plot_pairs(d, HERE/"右移配对.svg")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true")
    main(parser.parse_args().export)
