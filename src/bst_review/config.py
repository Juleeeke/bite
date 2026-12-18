"""Project paths, configuration loader, and physical constants."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIGS_DIR = PROJECT_ROOT / "configs"
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
TEMPLATES_DIR = DATA_DIR / "templates"
DEFAULT_DB_PATH = PROCESSED_DATA_DIR / "bst_thermoelectric.db"

# Physical constants (SI)
BOLTZMANN_K_J_PER_K = 1.380649e-23
ELEMENTARY_CHARGE_C = 1.602176634e-19
PLANCK_H_J_S = 6.62607015e-34
ELECTRON_MASS_KG = 9.1093837015e-31
GRAVITY_M_PER_S2 = 9.80665
HV_TO_GPA = 0.00980665  # 1 HV (kgf/mm^2) = 9.80665 MPa = 0.00980665 GPa


def load_yaml_config(filename: str) -> dict[str, Any]:
    """Load a YAML configuration file from the configs/ directory."""
    path = CONFIGS_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Configuration file not found: {path}")
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_schema_config() -> dict[str, Any]:
    return load_yaml_config("schema_config.yaml")


def load_search_config() -> dict[str, Any]:
    return load_yaml_config("search_queries.yaml")
