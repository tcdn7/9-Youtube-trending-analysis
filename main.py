import json
from collections import defaultdict
from typing import Dict, List

from src.data_loader import load_csv, RAW_DATA_DIR
from src.utils import extract_country_code, list_raw_fies
from src.merge import load_all_csv_files, load_category_mapping, save_processed_df
from src.cleaning import clean_global_df
from src.features import build_feature_df
from src.advanced_eda import (
    compute_correlations,
    plot_correlation_heatmap,
    plot_boxplots_for_outliers,
    summarize_extreme_videos,
)
from src.eda import (
    plot_top_categories,
    plot_country_distribution,
    plot_top_channels,
    plot_views_distribution,
    plot_trending_over_time,
)


def summarize_country_files() -> None:
    csv_files, json_files = list_raw_fies()

    country_info: Dict[str, Dict[str, List[str]]] = defaultdict(
        lambda: {"csv": [], "json": []}
    )

    for csv_path in csv_files:
        country_code = extract_country_code(csv_path)
        country_info[country_code]["csv"].append(csv_path.name)

    for json_path in json_files:
        country_code = extract_country_code(json_path)
        country_info[country_code]["json"].append(json_path.name)

    countries = sorted(country_info.keys())
    print(f"Found countries: {countries}\n")

    print("CSV files:")
    for csv_path in csv_files:
        print(f" - {csv_path.name}")
    print("\nJSON files:")
    for json_path in json_files:
        print(f" - {json_path.name}")

    print("\nCountry file summary:")
    print("-" * 40)
    for country in countries:
        csv_status = "OK" if country_info[country]["csv"] else "MISSING"
        json_status = "OK" if country_info[country]["json"] else "MISSING"
        print(f"{country} -> CSV: {csv_status} | JSON: {json_status}")


def inspect_csv_structures() -> None:
    csv_files, _ = list_raw_fies()

    print("\nCSV structure details:")
    print("-" * 40)

    for csv_path in csv_files:
        country_code = extract_country_code(csv_path)

        try:
            df = load_csv(csv_path.name)
        except Exception as exc:
            print(f"\n[{country_code}] {csv_path.name}")
            print(f"Failed to load CSV due to: {exc}")
            continue

        print(f"\n[{country_code}] {csv_path.name}")
        print(f"Shape: {df.shape}")
        print("Columns:")
        print(list(df.columns))


def inspect_json_categories() -> None:
    _, json_files = list_raw_fies()

    print("\nJSON category file details:")
    print("-" * 40)

    for json_path in json_files:
        country_code = extract_country_code(json_path)

        with open(json_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        items = data.get("items", [])
        print(f"\n[{country_code}] {json_path.name}")
        print(f"Total items: {len(items)}")

        if items:
            first_item = items[0]
            snippet = first_item.get("snippet", {})
            category_id = first_item.get("id", "N/A")
            category_title = snippet.get("title", "N/A")

            print(f"Example category id   : {category_id}")
            print(f"Example category title: {category_title}")
        else:
            print("No items found in JSON")


def main() -> None:

    print("=== LOADING MULTI-COUNTRY CSV FILES ===")
    df_global = load_all_csv_files()
    print(f"Loaded combined dataset: {df_global.shape}")

    print("\n=== LOADING CATEGORY MAPPINGS ===")
    category_map = load_category_mapping()

    print("\n=== APPLYING DATA CLEANING ===")
    df_clean = clean_global_df(df_global, category_map)
    print(f"Cleaned dataset: {df_clean.shape}")

    print("\n=== SAVING PROCESSED DATA ===")
    save_processed_df(df_clean)

    # BASIC GLOBAL EDA (from previous section)

    print("\n=== RUNNING GLOBAL EDA ===")
    plot_top_categories(df_clean, save=True)
    plot_country_distribution(df_clean, save=True)
    plot_top_channels(df_clean, save=True)
    plot_views_distribution(df_clean, save=True)
    plot_trending_over_time(df_clean, save=True)

    # ADVANCED EDA & FEATURE ENGINEERING

    print("\n=== BUILDING FEATURE DATAFRAME ===")
    df_features = build_feature_df(df_clean)

    print("\n=== COMPUTING CORRELATIONS ===")
    corr = compute_correlations(df_features)

    print("\n=== PLOTTING CORRELATION HEATMAP ===")
    plot_correlation_heatmap(df_features, save=True)

    print("\n=== PLOTTING BOXPLOTS FOR OUTLIERS ===")
    plot_boxplots_for_outliers(df_features, save=True)

    print("\n SUMMARIZING EXTREME VIDEOS (TOP 1% BY VIEWS) ===")
    summarize_extreme_videos(df_features, quantile=0.99)

    print("\n[INFO] All processes completed successfully.")


if __name__ == "__main__":
    main()
