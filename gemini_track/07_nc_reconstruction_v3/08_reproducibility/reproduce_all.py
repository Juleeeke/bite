#!/usr/bin/env python3
"""
One-command reproduction entry point for Gemini Track Round 3 (v3).

Runs entirely on relative paths anchored to 07_nc_reconstruction_v3/.
Usage:
    python 08_reproducibility/reproduce_all.py [--with-figures] [--run-tests]
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

REP_DIR = Path(__file__).resolve().parent
V3_ROOT = REP_DIR.parent
SRC_DIR = REP_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from build_v3_all import build_all


def main() -> int:
    parser = argparse.ArgumentParser(description="Reproduce Round 3 (v3) database, physics, statistics, mechanism matrix, and optional figures/tests.")
    parser.add_argument("--with-figures", action="store_true", help="Also regenerate diagnostic/publication figures from v3 tables.")
    parser.add_argument("--run-tests", action="store_true", help="Run pytest automated verification suite after building.")
    args = parser.parse_args()

    print(f"[reproduce_all] V3_ROOT = {V3_ROOT}")
    summary = build_all(V3_ROOT)
    print(f"[reproduce_all] Built database ({summary['paired_studies_total']['value']} primary / {summary['total_pairs_including_secondary']['value']} total pairs, {summary['cell_level_total_rows']['value']} cell rows).")
    print(f"[reproduce_all] Primary RT Tier 1 gain = {summary['primary_RT_Tier1_geom_mean_pct']['value']:+.2f}% (n={summary['primary_RT_Tier1_n']['value']}); Secondary Peak Tier 1 gain = {summary['secondary_Peak_Tier1_geom_mean_pct']['value']:+.2f}% (n={summary['secondary_Peak_Tier1_n']['value']}).")
    print(f"[reproduce_all] Grade A mechanisms = {summary['grade_A_mechanisms_count']['value']}; Grade B = {summary['grade_B_mechanisms_count']['value']}.")

    if args.with_figures:
        fig_script = SRC_DIR / "generate_v3_figures.py"
        if fig_script.exists():
            print("[reproduce_all] Generating v3 figures...")
            subprocess.run([sys.executable, str(fig_script)], check=True)
        else:
            print("[reproduce_all] Figure script not yet present; skipping.")

    if args.run_tests:
        test_dir = REP_DIR / "tests"
        print("[reproduce_all] Running pytest suite...")
        subprocess.run([sys.executable, "-m", "pytest", "-v", str(test_dir)], check=True)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
