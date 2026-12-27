# Reproducibility Package: Four Decades of $zT(T)$ Peak Migration in $\mathrm{Bi}_2\mathrm{Te}_3$-Based Thermoelectrics

**Accompanying Manuscript:**
*Bringing the Peak Back to Room Temperature: Four Decades of $zT(T)$ Peak Migration, Transport Re-evaluation, and Cooling Co-Design in $\mathrm{Bi}_2\mathrm{Te}_3$-Based Thermoelectrics*

**Archive Purpose:**
This reproducibility package provides the complete, Crossref/OpenAlex-verified open datasets, physics recalculation library, statistical analysis scripts, figure-rendering pipelines, and one-command numerical verification suite required to reproduce every quantitative claim, statistical hypothesis test, table, and figure in the main review manuscript and Supplementary Information (SI).

---

## 1. Overview of the Open Dataset & Analysis Architecture

The repository implements an end-to-end, audit-ready scientific workflow spanning 1980–2026:

1. **Verified Multi-Era Bibliographic Pool (`data/literature_pool_verified.csv`)**: 390 Crossref/OpenAlex-verified unique DOIs (379 primary bulk/device studies + 11 foundational review and transport-methodology references; 341 unique references cited directly in the main text), balanced across four eras (`1980–1999`, `2000–2007`, `2008–2017`, `2018–2026`) and 50 publishers without single-publisher dominance.
2. **Curated Peak-Migration Quantitative Database (`data/bst_zt_peak_migration_db.csv`)**: 215 structured quantitative records across 201 unique publications (`190` p-type BST primary records, `19` n-type BTS companion records, `6` classical binary $\mathrm{Bi}_2\mathrm{Te}_3$ baselines), stratified into three progressive credibility tiers:
   - **Full Database** ($N = 215$; p-BST $N = 190$)
   - **High-Confidence Full-Text Core** ($N = 159$; p-BST $N = 145$) — full-text verified, passing $\pm 5\%$ algebraic closure ($zT_{\mathrm{calc}} = S^2\sigma T/\kappa$), and free of explicit cross-axis anisotropy risk
   - **Strictly Co-Directional Core** ($N = 103$; p-BST $N = 93$) — electrical and thermal transport explicitly verified along the identical crystallographic/pressing axis (or confirmed $<5\%$ directional isotropy)
3. **Uniform Single-Parabolic-Band (SPB) & Inelastic Lorenz Re-Evaluation (`data/bst_physics_recalculated.csv`, `data/lorenz_inelastic_sensitivity.csv`)**: Exact adaptive Gauss–Kronrod Fermi–Dirac quadrature ($r = -1/2$) for reduced chemical potential $\eta$, elastic Lorenz number $L_{\mathrm{SPB}}$, Snyder weighted mobility $\mu_W$, SPB quality factor $B_{\mathrm{SPB}}$, density-of-states effective mass $m_d^*$, strict $T(S_{\max})$-only Goldsmid–Sharp gap $E_{g,\mathrm{GS}}$, constant-$L_0$ ($2.45\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$) underestimation bias, and a 7-level inelastic scattering sensitivity sweep ($f = L/L_{\mathrm{SPB}} \in [0.70, 1.00]$) across 47 paired control-vs.-modified core experiments.
4. **Unextrapolated $zT(T)$ Curves & Window Integrals (`data/zt_temperature_curves.csv`, `data/curve_window_integrals.csv`)**: 48 measured temperature profiles (398 points, 1996–2025) integrated strictly inside measured bounds via exact trapezoidal quadrature over $250\text{–}320\;\mathrm{K}$, $300\text{–}350\;\mathrm{K}$, $300\text{–}400\;\mathrm{K}$, and $300\text{–}450\;\mathrm{K}$ to quantify cross-window rank inversions.
5. **Self-Consistent p–n Coupled Cooling Validation & Counterfactuals (`data/device_cooling_validation.csv`, `data/cooling_counterfactual_simulation.csv`)**: 15 experimental single-stage Peltier cooling datasets (11 near-ambient $T_h = 298\text{–}303\;\mathrm{K}$ + 4 elevated-$T_h$ $323\text{–}350\;\mathrm{K}$) plus 22 counterfactual simulations pairing right-shifted, mid-temperature, and RT-anchored p-BST legs with commercial ($zT_n = 0.80$) and advanced ($zT_n = 1.20$) n-legs at $T_h = 300\;\mathrm{K}$.

---

## 2. Directory Layout & File Manifest

All paths below are relative to `review_rt_migration/`:

```text
review_rt_migration/
├── data/                                    # 8 core archival CSV datasets (UTF-8 with BOM)
│   ├── literature_pool_verified.csv         # 390 rows × 16 cols — Verified 1980–2026 bibliographic pool
│   ├── bst_zt_peak_migration_db.csv         # 215 rows × 59 cols — Primary curated quantitative database
│   ├── bst_physics_recalculated.csv         # 215 rows × 57 cols — Uniform SPB, μ_W, B_SPB, m_d*, E_g,GS
│   ├── zt_temperature_curves.csv            # 398 rows × 12 cols — 48 unextrapolated zT(T) curves
│   ├── curve_window_integrals.csv           #  48 rows × 22 cols — Trapezoidal window-averaged zT integrals
│   ├── lorenz_inelastic_sensitivity.csv     # 518 rows × 14 cols — 74 samples × 7 inelastic f-levels [0.70–1.00]
│   ├── device_cooling_validation.csv        #  15 rows × 27 cols — Experimental single-stage Peltier modules
│   ├── cooling_counterfactual_simulation.csv#  22 rows × 13 cols — Controlled p–n coupled counterfactuals
│   └── interim/                             # Intermediate audit logs & cached API metadata (non-authoritative)
├── scripts/                                 # Reproducible computation, plotting & export pipeline
│   ├── physics_lib.py                       # Exact CODATA SI Fermi–Dirac SPB & quadratic cooling library
│   ├── 01_inventory_existing_assets.py ...  # Stage 1–2 bibliographic harvest, verification & curation scripts
│   ├── 12_step2_backfill_closure_and_curves.py # Closure gate (±5%), tier classification & curve assembly
│   ├── 13_step3_transport_physics.py        # Generates bst_physics_recalculated.csv & lorenz_inelastic_sensitivity.csv
│   ├── 14_step3_migration_statistics.py     # Generates curve_window_integrals.csv & hypothesis test summaries
│   ├── 15_step4_cooling_device_validation.py# Generates device_cooling_validation.csv & cooling_counterfactual_simulation.csv
│   ├── plot_stage3_figures.py               # Generates Figs. 2, 4, 5, 6, 7, 9, 10 (PDF + 300 DPI PNG)
│   ├── plot_new_figures_1_3_8.py            # Generates Fig. 1 (vector physics schematic) & Figs. 3, 8 (collages)
│   ├── compile_and_audit_manuscript.py      # Deterministic sequential [1..341] citation compiler & consistency check
│   └── build_exports.py                     # Publication PDF (Pandoc + Typst) & DOCX (Pandoc + OOXML) builder
├── figures/                                 # Final publication figures (Fig1–Fig10, PDF + 300 DPI PNG pairs)
├── manuscript/                              # Source Markdown manuscripts
│   ├── BST_RT_Migration_Review_EN.md        # Main review manuscript (compiled, 341 references)
│   └── BST_RT_Migration_SI_EN.md            # Supplementary Information (Sections S1–S5)
├── export/                                  # Compiled publication deliverables (PDF & DOCX for Main + SI)
└── reproducibility/                         # Archival documentation & independent verification suite
    ├── README_Reproducibility.md            # This document
    ├── DATA_DICTIONARY.md                   # Complete 220-column schema specification for all 8 core CSVs
    ├── verify_all_manuscript_numbers.py     # Zero-cache independent CSV-to-manuscript numerical auditor
    └── verification_report.md               # Latest timestamped PASS/FAIL audit report
```

---

## 3. Software Environment & Dependencies

### Core Python Runtime (Required for Data Analysis, Verification & Quantitative Figures)

- **Python**: `>= 3.10` (tested and verified on **Python 3.13.5** on macOS arm64)
- **Required Python packages**:

| Package | Minimum Version | Verified Reference Version | Used By |
| :--- | :---: | :---: | :--- |
| `numpy` | `>= 1.24` | `2.5.5` | `physics_lib.py`, `13`–`15`, plotting, verification |
| `scipy` | `>= 1.11` | `1.18.1` | Exact Fermi–Dirac `quad`/`brentq`, Spearman & Wilcoxon tests |
| `pandas` | `>= 2.0` | `3.1.2` | `verify_all_manuscript_numbers.py`, tabular analysis |
| `matplotlib` | `>= 3.8` | `3.11.2` | `plot_stage3_figures.py`, `plot_new_figures_1_3_8.py` |
| `pymupdf` (`fitz`) | `>= 1.24` | `2.2` *(PyMuPDF)* | `plot_new_figures_1_3_8.py` (Figs. 3 & 8 extraction), PDF QA |
| `Pillow` (`PIL`) | `>= 10.0` | `13.0.0` | `plot_new_figures_1_3_8.py` (high-DPI collage compositing) |

Quick virtual environment setup:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "numpy>=1.24" "scipy>=1.11" "pandas>=2.0" "matplotlib>=3.8" "pymupdf>=1.24" "Pillow>=10.0"
```

### Optional Typesetting Toolchain (Only Required to Rebuild Publication PDF/DOCX Exports)

- **Pandoc**: `>= 3.1` (verified on **Pandoc 3.7.0.2**, e.g. `/opt/homebrew/bin/pandoc`)
- **Typst**: `>= 0.12` (verified on **Typst 0.15.1**, e.g. `/opt/homebrew/bin/typst`)
- **Fonts for Typst PDF compilation**: `STIX Two Text`, `STIX Two Math`, and `Helvetica Neue` (or Arial/DejaVu fallback).

---

## 4. Step-by-Step Reproduction Guide

All commands below assume the working directory is `review_rt_migration/` (replace `python` with the path to your virtual environment interpreter, e.g. `../.venv/bin/python`).

> **Note on Absolute Root Paths in Legacy Pipeline Scripts:** Scripts `13`–`15`, `plot_stage3_figures.py`, `plot_new_figures_1_3_8.py`, and `build_exports.py` define a module-level `ROOT` constant pointing to the original project directory. When running from a cloned Zenodo/GitHub checkout on another machine, update `ROOT = Path(__file__).resolve().parents[2]` (or adjust `ROOT` to your local checkout parent) before executing those scripts. By contrast, `reproducibility/verify_all_manuscript_numbers.py` resolves paths **strictly relative to `__file__`** and runs out-of-the-box on any machine without editing!

### Step 0 — Physics Library Self-Test (Optional Sanity Check)

Verify CODATA SI constants, exact Fermi–Dirac inversion ($S = 200\;\mu\mathrm{V\,K}^{-1} \Rightarrow L_{\mathrm{SPB}} = 1.6198\times 10^{-8}\;\mathrm{W\,\Omega\,K}^{-2}$), Snyder weighted mobility, and the self-consistent quadratic cooling solver:

```bash
python scripts/physics_lib.py
```

### Step 1 — Uniform SPB Transport & Inelastic Lorenz Recalculation

Reads `data/bst_zt_peak_migration_db.csv` and deterministically regenerates `data/bst_physics_recalculated.csv` (215 rows) and `data/lorenz_inelastic_sensitivity.csv` (518 rows across $f \in \{0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00\}$):

```bash
python scripts/13_step3_transport_physics.py
```

### Step 2 — Curve Window Integrals & Cross-Era Migration Statistics

Reads `data/bst_zt_peak_migration_db.csv`, `data/bst_physics_recalculated.csv`, and `data/zt_temperature_curves.csv`, computes exact unextrapolated trapezoidal averages (`data/curve_window_integrals.csv`), and outputs full three-track era summaries, Spearman correlations, Wilcoxon paired tests, and dose-selection diagnostics:

```bash
python scripts/14_step3_migration_statistics.py
```

### Step 3 — Single-Stage Cooling Module Audit & Counterfactual Simulations

Recomputes the self-consistent p–n coupled quadratic cold-side limits and empirical retention ratios for all 15 experimental Peltier modules (`data/device_cooling_validation.csv`) and 22 controlled counterfactual scenarios (`data/cooling_counterfactual_simulation.csv`):

```bash
python scripts/15_step4_cooling_device_validation.py
```

### Step 4 — Regenerate Publication Figures (PDF + 300 DPI PNG)

Regenerate all 7 quantitative data-driven figures (`Fig2`, `Fig4`, `Fig5`, `Fig6`, `Fig7`, `Fig9`, `Fig10`) directly from the CSV datasets:

```bash
python scripts/plot_stage3_figures.py
```

Regenerate the original vector physics schematic (`Fig1`) and literature microstructure collages (`Fig3`, `Fig8`; note that panels in `Fig3` and `Fig8` require local copies of the copyrighted source PDFs for pixel extraction and cannot be redistributed directly under CC-BY):

```bash
python scripts/plot_new_figures_1_3_8.py
```

### Step 5 — One-Command Independent Numerical Verification (Recommended First Check)

Independently reads **only** the 8 archival CSV files in `data/` (zero JSON caches), re-solves SPB physics, trapezoidal integrals, nonparametric statistical tests, metrological audits, and quadratic cooling bounds from scratch, compares every headline quantitative claim against `manuscript/BST_RT_Migration_Review_EN.md`, writes `reproducibility/verification_report.md`, and returns exit code `0` if and only if **100% of checks PASS**:

```bash
python reproducibility/verify_all_manuscript_numbers.py
```

### Step 6 — Rebuild Publication PDF & DOCX Deliverables (Optional)

```bash
python scripts/build_exports.py
```

---

## 5. Data Provenance, Integrity & Reproducibility Guarantees

- **Zero Synthetic Imputation**: Missing transport, Hall, or peak-temperature fields in primary sources are preserved strictly as empty cells (`NaN`), never inferred or filled by regression.
- **Zero Curve Extrapolation**: Trapezoidal window averages in `curve_window_integrals.csv` are evaluated strictly within measured $[T_{\mathrm{start}}, T_{\mathrm{end}}]$ bounds (within $\pm 3.5\;\mathrm{K}$ endpoint tolerance); curves starting at $300\;\mathrm{K}$ are left blank for the $250\text{–}320\;\mathrm{K}$ window rather than extrapolated.
- **Strict Goldsmid–Sharp Convention**: $E_{g,\mathrm{GS}} = 2e|S_{\max}|T(S_{\max})$ is calculated exclusively from verified interior $S(T)$ maxima; $T(zT_{\max})$ is never substituted for $T(S_{\max})$.
- **Algebraic Closure Transparency**: Records failing the $\pm 5\%$ closure gate ($|zT_{\mathrm{calc}} - zT_{\mathrm{rep}}| / zT_{\mathrm{rep}} > 5\%$) are retained openly in the full database (`closure_status = FLAG_>5%`) and excluded from the High-Confidence Core (`in_high_conf_core = False`).
- **Exact Schema Specification**: Consult [`DATA_DICTIONARY.md`](./DATA_DICTIONARY.md) for the complete 220-column schema specification, allowed categorical enumerations, units, and missing-value semantics across all 8 core CSVs.

---

## 6. Licensing, Attribution & Citation

### Dual Open License (Recommended Zenodo Deposit Configuration)

- **Curated Datasets & Documentation (`data/*.csv`, `reproducibility/*.md`)**: Released under **Creative Commons Attribution 4.0 International (CC BY 4.0)** (`https://creativecommons.org/licenses/by/4.0/`). Users may share and adapt the curated tables with appropriate attribution to this review and the underlying primary publications (identified by DOI in every row).
- **Analysis, Physics, Verification & Plotting Code (`scripts/*.py`, `reproducibility/verify_all_manuscript_numbers.py`)**: Released under the **MIT License** (`https://opensource.org/licenses/MIT`).
- **Third-Party Copyright Notice**: Reproduced experimental micrographs in composite figures (`Fig3`, `Fig8`) remain subject to the original publishers' copyright / license terms cited in the respective figure captions and are not covered by the MIT or CC BY 4.0 repository licenses unless explicitly noted as CC BY 4.0 in the caption.

### Citation Template

If you use the curated datasets, SPB/inelastic Lorenz audit scripts, or cooling co-design benchmarks in your research, please cite both the review article and the Zenodo archival snapshot:

```bibtex
@article{BST_RT_Migration_Review_2026,
  title   = {Bringing the Peak Back to Room Temperature: Four Decades of zT(T) Peak Migration, Transport Re-evaluation, and Cooling Co-Design in Bi2Te3-Based Thermoelectrics},
  author  = {[Authors To Be Finalized Upon Submission]},
  journal = {[Target Journal]},
  year    = {2026},
  doi     = {[Manuscript DOI Upon Publication]}
}

@dataset{BST_RT_Migration_Dataset_2026,
  title     = {Open Dataset and Reproducibility Code for Four Decades of zT(T) Peak Migration in Bi2Te3-Based Thermoelectrics (1980--2026)},
  author    = {[Authors To Be Finalized Upon Submission]},
  publisher = {Zenodo},
  version   = {1.0.0},
  year      = {2026},
  doi       = {10.5281/zenodo.XXXXXXX}
}
```
