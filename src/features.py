from typing import Any

import pandas as pd
import numpy as np


def add_like_ratio(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    like_base = df["likes"] + df["dislikes"]
    like_base_safe = like_base.replace(0, np.nan)

    df["like_ratio"] = df["likes"] / like_base_safe
    df["like_ratio"] = df["like_ratio"].clip(lower=0, upper=1)

    return df


def add_comment_rate(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    views_safe = df["views"].replace(0, np.nan)
    df["comments_per_view"] = df["comment_count"] / views_safe

    return df


def add_log_views(df: pd.DataFrame) -> pd.DataFrame:

    df.copy()
    df["log_views"] = np.log10(df["views"] + 1)
    return df


def build_feature_df(df: pd.DataFrame) -> pd.DataFrame:

    df_feat: pd.DataFrame = df.copy()
    df_feat = add_like_ratio(df_feat)
    df_feat = add_comment_rate(df_feat)
    df_feat = add_log_views(df_feat)

    return df_feat
