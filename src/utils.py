from pathlib import Path
from typing import Dict, List, Tuple


def get_raw_data_dir() -> Path:
    base_dir = Path(__file__).resolve().parents[1]
    raw_data_dir = base_dir / "data" / "raw"
    if not raw_data_dir.exists():
        raise FileNotFoundError(f"Raw data directory not found: {raw_data_dir}")
    return raw_data_dir


def list_raw_fies() -> Tuple[List[Path], List[Path]]:
    raw_dir = get_raw_data_dir()

    csv_files = sorted(raw_dir.glob("*.csv"))
    json_files = sorted(raw_dir.glob("*.json"))

    return csv_files, json_files


def extract_country_code(filename: Path) -> str:
    stem = filename.stem

    lower_stem = stem.lower()
    if lower_stem.endswith("videos"):
        country = stem[: -len("videos")]
        return country

    if lower_stem.endswith("_category_id"):
        country = stem[: -len("_category_id")]
        return country

    raise ValueError(f"Cannot extract country code from filename: {filename}")


def get_visuals_dir() -> Path:
    """
    Return the path to the visuals directory and create it if needed.
    """
    base_dir = Path(__file__).resolve().parents[1]
    visuals_dir = base_dir / "visuals"
    visuals_dir.mkdir(exist_ok=True)
    return visuals_dir
