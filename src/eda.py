import pandas as pd
import matplotlib.pyplot as plt

from src.utils import get_visuals_dir

plt.style.use("ggplot")


def plot_top_categories(df: pd.DataFrame, top_n: int = 10, save: bool = False) -> None:
    category_views = (
        df.groupby("category_name")["views"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
    )

    category_views_billion = category_views / 1e9

    plt.figure(figsize=(12, 6))
    category_views_billion.plot(kind="bar")
    plt.title(f"Top {top_n} Categories by Total Views")
    plt.xlabel("Category")
    plt.ylabel("Total Views (Billions)")
    plt.tight_layout()

    if save:
        out_path = get_visuals_dir() / "top_categories.png"
        plt.savefig(out_path, dpi=300, bbox_inches="tight")

    plt.show()


def plot_country_distribution(df: pd.DataFrame, save: bool = False) -> None:
    country_counts = df["country"].value_counts()

    plt.figure(figsize=(10, 5))
    country_counts.plot(kind="bar", color="steelblue")
    plt.title("Trending Video Count by Country")
    plt.xlabel("Country")
    plt.ylabel("Number of Trending Videos")
    plt.tight_layout()

    if save:
        out_path = get_visuals_dir() / "country_counts.png"
        plt.savefig(out_path, dpi=300, bbox_inches="tight")

    plt.show()


def plot_top_channels(df: pd.DataFrame, top_n: int = 20, save: bool = False) -> None:
    top_channels = df["channel_title"].value_counts().head(top_n)

    plt.figure(figsize=(12, 6))
    top_channels.plot(kind="bar")
    plt.title(f"Top {top_n} Channels by Trending Count")
    plt.xlabel("Channel")
    plt.ylabel("Count")
    plt.tight_layout()

    if save:
        out_path = get_visuals_dir() / "top_channels.png"
        plt.savefig(out_path, dpi=300, bbox_inches="tight")

    plt.show()


def plot_views_distribution(df: pd.DataFrame, save: bool = False) -> None:
    plt.figure(figsize=(10, 5))
    df["views"].hist(bins=60, log=True)
    plt.title("View Count Distribution (Log Scale)")
    plt.xlabel("Views")
    plt.ylabel("Frequency (log scale)")
    plt.tight_layout()
    if save:
        out_path = get_visuals_dir() / "views_hist_log.png"
        plt.savefig(out_path, dpi=300, bbox_inches="tight")

    plt.show()


def plot_trending_over_time(df: pd.DataFrame, save: bool = False) -> None:
    df_time = df.set_index("trending_date")
    weekly_trends = df_time.resample("W").size()

    threshold = weekly_trends.median() * 0.5
    clean_weeks = weekly_trends[weekly_trends > threshold]

    rolling_avg = clean_weeks.rolling(window=4, min_periods=1).mean()

    plt.figure(figsize=(14, 6))
    clean_weeks.plot(label="4-Week Rolling Average", color="steelblue")
    plt.title("Trending Video Volume Over Time (Cleaned & Smoothed)")
    plt.xlabel("Date")
    plt.ylabel("Trending Count")
    plt.legend()
    plt.tight_layout()

    if save:
        out_path = get_visuals_dir() / "weekly_trending.png"
        plt.savefig(out_path, dpi=300, bbox_inches="tight")

    plt.show()
