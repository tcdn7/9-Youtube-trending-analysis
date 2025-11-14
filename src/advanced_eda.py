from typing import List

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from src.utils import get_visuals_dir


def compute_correlations(df: pd.DataFrame) -> pd.DataFrame:

    numeric_df = df.select_dtypes(include="number")
    corr = numeric_df.corr()

    print("\n=== CORRELATION MATRIX (NUMERICAL FEATURES) ===")
    print(corr.round(3))

    return corr


def plot_correlation_heatmap(df: pd.DataFrame, save: bool = False) -> None:

    cols_of_interest: List[str] = [
        "views",
        "likes",
        "dislikes",
        "comment_count",
        "like_ratio",
        "comments_per_view",
        "log_views",
    ]

    cols_available = [c for c in cols_of_interest if c in df.columns]

    corr = df[cols_available].corr()

    plt.figure(figsize=(10, 8))
    im = plt.imshow(corr.values, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar(im, fraction=0.046, pad=0.04)
    plt.xticks(
        ticks=np.arange(len(cols_available)),
        labels=cols_available,
        rotation=45,
        ha="right",
    )
    plt.yticks(
        ticks=np.arange(len(cols_available)),
        labels=cols_available,
    )
    plt.title("Correlation Heatmap of Key Numerical Features")
    plt.tight_layout()

    if save:
        plt.savefig(
            get_visuals_dir() / "correlation_heatmap.png",
            dpi=300,
            bbox_inches="tight",
            facecolor="white",
        )

    plt.show()


def plot_boxplots_for_outliers(df: pd.DataFrame, save: bool = False) -> None:

    cols = [
        "views",
        "likes",
        "dislikes",
        "comment_count",
        "like_ratio",
        "comments_per_view",
        "like_ratio",
    ]
    cols = [c for c in cols if c in df.columns]

    df_log = df[cols].apply(lambda x: np.log10(x + 1))

    plt.figure(figsize=(14, 6))
    df_log.boxplot()
    plt.xticks(rotation=45, ha="right")
    plt.title("Log10(Value)")
    plt.ylabel("Log-Scaled Boxplots of Engagement Metrics")
    plt.tight_layout()

    if save:
        plt.savefig(
            get_visuals_dir() / "boxplots_log.png",
            dpi=300,
            bbox_inches="tight",
            facecolor="white",
        )

    plt.show()


def summarize_extreme_videos(df: pd.DataFrame, quantile: float = 0.99) -> None:

    threshold = df["views"].quantile(quantile)
    extreme_df = df[df["views"] >= threshold]

    print(f"\n=== EXTREME VIDEOS SUMMARY (views >= {threshold:,.0f}) ===")
    print(f"Number of extreme videos: {len(extreme_df)}")

    metrics = ["like_ratio", "comments_per_view"]
    metrics = [m for m in metrics if m in extreme_df.columns]

    if metrics:
        print("\nEngagement metrics for extreme videos:")
        summary = extreme_df[metrics].agg(["mean", "median", "min", "max"])
        print(summary.round(4))

    if "category_name" in extreme_df.columns:
        print("\nTop categories among extreme videos:")
        print(extreme_df["category_name"].value_counts().head(10))

    if "country" in extreme_df.columns:
        print("\nCountry distribution among extreme videos:")
        print(extreme_df["country"].value_counts())
