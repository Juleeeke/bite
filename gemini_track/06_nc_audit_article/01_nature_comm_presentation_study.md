# Nature Communications Presentation & Visual Benchmark Study

> **Audit Basis**: Direct visual inspection of 2025 *Nature Communications* thermoelectric articles and our #1 methodological competitor in `data/raw/pdfs/`:
> 1. **Candolfi et al. (2025)**, *Nature Communications* 16, 11528 (`10.1038/s41467-025-66578-y`) — metrology/physics challenge to conventional Wiedemann–Franz $\kappa_L$ claims in $\mathrm{Bi}_{0.4}\mathrm{Sb}_{1.6}\mathrm{Te}_3$.
> 2. **Zhou et al. (2025)**, *Nature Communications* 16, 7645 (`10.1038/s41467-025-62611-2`) — multi-panel synthesis/transport/device presentation in BST.
> 3. **Liu et al. (2025)**, *Nature Communications* 16, 9775 (`10.1038/s41467-025-64749-5`) — hierarchical microstructure + statistical bar/scatter evidence layout.
> 4. **Kumari et al. (2025)**, *Sci. Technol. Adv. Mater.: Methods* 5, 2586299 (`10.1080/27660400.2025.2586299`) — #1 competitor using Starrydata2 cross-paper aggregation + reference BST benchmark.

---

## 1. Competitive Positioning vs. Kumari et al. (2025)

| Dimension | Kumari et al. (2025, *STAM: Methods*) | This Study (*Nature Communications* Audit) |
| :--- | :--- | :--- |
| **Data unit** | Unpaired cross-paper curves pooled from Starrydata2 | Strictly **within-paper paired** (`ctrl` vs. `mod`) verified directly from 71 PDFs (53 paired papers, 68 pairs, 136 verified rows) |
| **Physical audit** | None (relies on Starrydata2 reported values) | **4-state cross-check validator** (`pass_checked`, `warning`, `not_checkable`, `fail`) catching Bhatt 2025 negative $\kappa_L$, Pindel 2026 & Deng 2018 cross-dir, and Qin 2022 text-vs-curve label swap |
| **Metrological floor** | Not applied | Benchmarked against **15–20% round-robin $zT$ uncertainty floor** (Borup 2015 EES; Alleno 2015 RSI) |
| **Lorenz stress test** | Uses standard SPB $L$ | Full $L \in [1.1, 2.0]\times 10^{-8}$ sweep anchored to **Candolfi 2025 14 T direct $L = 1.25\times 10^{-8}$** across 61 pairs |
| **Causal/bias tests** | Qualitative comparison to own reference BST (`1.163` A-axis / `0.995` C-axis) | **Oldham's test + Pitman–Morgan variance ratio**, **Vevea–Hedges selection MLE**, **zero-cliff caliper test**, **DerSimonian–Laird RE + paper-clustered bootstrap + LOO**, **dual-pass curve digitization** |
| **Role of Kumari 2025** | Primary reference benchmark | Explicitly adopted as our **external physical control benchmark**, revealing that 43/51 (84.3%) published controls start below Kumari's SPS A-axis reference (`1.163`) |

---

## 2. Exact Visual & Editorial Design Specification Adopted for All Figures (Figs. 1–6, S1–S3)

1. **Panel Labeling (Strict Nature Portfolio Standard)**:
   - Bold lowercase sans-serif letters **`a`**, **`b`**, **`c`**, **`d`** (no parentheses, no periods) placed flush outside the top-left of each axes frame (`fontsize=12–13`, `fontweight="bold"`).
2. **Colorblind-Safe Nature Scientific Palette (Okabe–Ito / NPG Muted)**:
   - Primary / Tier 1 / Robust: Deep Teal `#0072B2` / `#009E73`
   - Secondary / Tier 2 / Attenuated: Warm Amber `#E69F00`
   - Caution / Tier 3 / Unreported: Vermilion `#D55E00`
   - Failure / Sign-Flip / Artifact: Crimson `#B2182B` / Plum `#882255`
   - Neutral / Reference / Control: Slate `#4D5D6D` & Light Grid `#E5E7EB`
3. **Typography & Spines**:
   - Clean sans-serif (`DejaVu Sans` / `Helvetica` / `Arial` fallback stack), axis labels `9.5–10 pt`, tick labels `8.5–9 pt`, annotations `8–8.5 pt`.
   - Open top/right spines on statistical charts (`top=False, right=False`), crisp `0.85 pt` left/bottom spines, subtle horizontal/vertical dashed reference grids (`alpha=0.35`, `lw=0.6`).
   - Direct data labeling and callout annotations (minimizing eye jumps to legends); exact sample sizes (`n=...`) and exact $p$-values printed directly on panels.
4. **Caption & Layout Standards for PDF Compilation**:
   - Nature Communications masthead styling: coral top rule (`#D14124`), bold `Article` badge + clean sans-serif title, metadata sidebar + unstructured ≤200-word Abstract, crisp declarative section headings, three-line booktabs tables (`Table 1 | ...`), and bold-title captions (`Fig. 1 | Declarative takeaway.`).
   - Strict zero-overlap layout: every single PNG (300 dpi) and every rendered PDF page visually inspected via `read_file`.
