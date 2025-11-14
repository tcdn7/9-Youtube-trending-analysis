from pathlib import Path
from typing import Union
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = BASE_DIR / "data" / "raw"


def load_csv(filename: Union[str, Path]) -> pd.DataFrame:

    filepath = Path(filename)

    if not filepath.is_absolute():
        filepath = RAW_DATA_DIR / filepath

    if not filepath.exists():
        raise FileNotFoundError(f"CSV file not found: {filepath}")

    try:
        return pd.read_csv(filepath, encoding="utf-8")
    except UnicodeDecodeError:
        print(
            f"[INFO] UTF-8 decoding failed for {filepath.name}, "
            "falling back to Latin-1 encoding."
        )
        return pd.read_csv(
            filepath,
            encoding="latin-1",
            encoding_errors="ignore",
        )
