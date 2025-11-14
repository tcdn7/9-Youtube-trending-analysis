from pathlib import Path
from typing import Dict, List

import json
import pandas as pd

from src.data_loader import load_csv, RAW_DATA_DIR
from src.utils import list_raw_fies, extract_country_code


def load_all_csv_files() -> pd.DataFrame:
    csv_files, _ = list_raw_fies()

    df_list: List[pd.DataFrame] = []

    for csv_path in csv_files:
        country = extract_country_code(csv_path)

        df = load_csv(csv_path.name).assign(country=country)

        df_list.append(df)

    global_df = pd.concat(df_list, ignore_index=True)

    return global_df


def load_category_mapping() -> Dict[str, Dict[str, str]]:
    _, json_files = list_raw_fies()

    category_map: Dict[str, Dict[str, str]] = {}

    for json_path in json_files:
        country = extract_country_code(json_path)

        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        mapping = {}
        for item in data.get("items", []):
            category_id = item.get("id")
            category_name = item.get("snippet", {}).get("title", "")

            mapping[str(category_id)] = category_name

        category_map[country] = mapping

    return category_map


def save_processed_df(df: pd.DataFrame, filename: str = "merged_global.csv") -> None:
    processed_dir = RAW_DATA_DIR.parent / "processed"
    processed_dir.mkdir(exist_ok=True)

    out_path = processed_dir / filename
    df.to_csv(out_path, index=False)

    print(f"[INFO] Saved merged dataset to: {out_path}")
