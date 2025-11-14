import pandas as pd


def clean_trending_date(df: pd.DataFrame) -> pd.DataFrame:
    df["trending_date"] = (
        df["trending_date"]
        .astype(str)
        .str.replace(".", "-", regex=False)
        .apply(lambda x: f"20{x[:2]}-{x[6:8]}-{x[3:5]}")
    )

    df["trending_date"] = pd.to_datetime(df["trending_date"], errors="coerce")

    return df


def convert_publish_time(df: pd.DataFrame) -> pd.DataFrame:
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    return df


def convert_boolean_columns(df: pd.DataFrame) -> pd.DataFrame:
    bool_cols = ["comments_disabled", "ratings_disabled", "video_error_or_removed"]

    for col in bool_cols:
        df[col] = df[col].astype(bool)

    return df


def clean_tags(df: pd.DataFrame) -> pd.DataFrame:
    df["tags"] = df["tags"].replace({"[none]": ""})
    return df


def fix_category_id(df: pd.DataFrame) -> pd.DataFrame:
    df["category_id"] = df["category_id"].astype(str)
    return df


def apply_category_names(df: pd.DataFrame, category_map: dict) -> pd.DataFrame:
    def map_category(row):
        country = row["country"]
        cat_id = row["category_id"]
        return category_map.get(country, {}).get(cat_id, None)

    df["category_name"] = df.apply(map_category, axis=1)
    return df


def clean_global_df(df: pd.DataFrame, category_map: dict) -> pd.DataFrame:
    df = clean_trending_date(df)
    df = convert_publish_time(df)
    df = fix_category_id(df)
    df = clean_tags(df)
    df = convert_boolean_columns(df)
    df = apply_category_names(df, category_map)

    return df
