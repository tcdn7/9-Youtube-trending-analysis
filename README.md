<p align="center">
  <img src="assets/youtube-trending-banner.gif" width="650" alt="YouTube Trending Analysis">
</p>

# YouTube Trending Video Analysis  
Advanced Multi-Country EDA, Feature Engineering & Insights  

This project performs a complete exploratory analysis of the **YouTube Trending Dataset**, covering multiple countries and deeply examining engagement patterns, temporal trends, category dominance, and statistical insights.  
The codebase is structured as a clean, modular Python project suitable for GitHub portfolios, hiring managers, data science interviews, and academic use.

---

# 📌 1. Project Overview

This dataset includes trending YouTube videos from **10+ countries**, containing millions of combined engagement signals:

- Views  
- Likes & Dislikes  
- Comments  
- Publish timestamps  
- Category metadata  
- Channel metadata  

The goal of this project is to:

- Consolidate multi-country CSV files  
- Clean and preprocess the dataset  
- Perform **advanced EDA**  
- Engineer meaningful new features  
- Generate actionable insights  
- Visualize global YouTube trends  
- Produce a structured, reusable analytics pipeline  

---

# 🗂 2. Project Structure

```text
9-youtube-trending-analysis/
│
├── assets/
│   └── youtube-trending-banner.gif      # README banner GIF
│
├── data/
│   ├── raw/                             # Original multi-country CSV + JSON files
│   └── processed/                       # Cleaned and merged dataset (generated)
│
├── src/
│   ├── __init__.py                      # Package marker
│   ├── data_loader.py                   # Robust CSV loader with encoding fallbacks
│   ├── merge.py                         # Multi-country merging logic
│   ├── cleaning.py                      # Core cleaning and type conversions
│   ├── features.py                      # Feature engineering functions
│   ├── eda.py                           # Global EDA plots
│   ├── advanced_eda.py                  # Correlations, outliers, extreme videos
│   └── utils.py                         # Helpers (path, listing, etc.)
│
├── visuals/
│   ├── top_categories.png
│   ├── country_counts.png
│   ├── top_channels.png
│   ├── views_hist_log.png
│   ├── weekly_trending.png
│   ├── correlation_heatmap.png
│   └── boxplots_log.png
│
├── main.py                              # Main pipeline runner
├── requirements.txt
├── .gitignore
└── README.md
```

This structure renders correctly on GitHub (vertical, readable, clean).

---

# 🔧 3. Installation

```bash
git clone <https://github.com/tcdn7/9-Youtube-trending-analysis>
cd 9-Youtube-trending-analysis
pip install -r requirements.txt
```

Run the full pipeline:

```bash
python main.py
```

This will:

- Load and merge all country-level CSV files  
- Attach category metadata from JSON files  
- Clean and normalize the dataset  
- Generate features and visualizations  
- Save the processed data to `data/processed/merged_global.csv`  
- Export plots into the `visuals/` directory  

---

# 🧹 4. Data Cleaning Pipeline

The project applies:

- Encoding correction (UTF-8 → Latin-1 fallback)  
- Missing and invalid value handling  
- `trending_date` and `publish_time` → proper `datetime`  
- `category_id` → `category_name` mapping (per country)  
- Boolean field normalization (`comments_disabled`, etc.)  
- Country tagging for each row  
- Export of a single consolidated dataset

The cleaned dataset is saved as:

```text
data/processed/merged_global.csv
```
> Note: Raw and processed CSV files are not tracked in this repository due to size limits.  
> Please download the YouTube Trending Dataset directly from Kaggle and place it under `data/raw/` before running the pipeline.
> Note: This file can be large; depending on GitHub limits you may choose to keep it locally and document the Kaggle download link instead.

---

# 🧠 5. Feature Engineering

The following custom features are added:

- `like_ratio = likes / (likes + dislikes)`  
- `comments_per_view = comment_count / views`  
- `log_views = log10(views + 1)`  

These engineered features help:

- Normalize heavy-tailed distributions  
- Compare engagement across videos and countries  
- Understand behavior beyond raw counts  

---

# 📊 6. Key Visualizations

All plots are saved under `visuals/`:

- `top_categories.png` – Top categories by total views (in billions)  
- `country_counts.png` – Number of trending entries per country  
- `top_channels.png` – Channels with the highest trending counts  
- `views_hist_log.png` – View count distribution (log scale)  
- `weekly_trending.png` – Weekly trending volume over time (smoothed)  
- `correlation_heatmap.png` – Correlations between engagement metrics  
- `boxplots_log.png` – Log-scaled boxplots of engagement metrics  

These figures are suitable for use in reports, slide decks and portfolio presentations.

---

# 📈 7. Advanced Insights

Some highlighted findings from the analysis:

- **Music dominates** the global trending landscape:  
  Over **75% of the top 1% most-viewed videos** belong to the *Music* category.

- **Views vs Likes vs Comments**:  
  - `views–likes` correlation ≈ **0.78**  
  - `likes–comment_count` correlation ≈ **0.79**  
  - `dislikes–comment_count` correlation ≈ **0.70**  
  This indicates that highly engaged videos typically receive *both* likes and comments.

- **Like ratio and virality are weakly related**:  
  `like_ratio–views` correlation is close to zero, which shows that being viral (high views) does **not** guarantee a higher like ratio.

- **Top 1% threshold**:  
  Videos in the top 1% by views exceed ~**20.5M** views each.  
  These extreme videos show:
  - Mean like_ratio ≈ **0.94**  
  - Mean comments_per_view ≈ **0.0026** (around 2–3 comments per 1,000 views)

- **Country bias**:  
  The majority of extreme videos come from a handful of countries (e.g. GB, US), highlighting both **user base differences** and **trending algorithm / data collection biases**.

---

# 🧪 8. Possible Extensions

Potential future work:

- Regression models to predict `log_views` using engagement metrics  
- Classification of **high-engagement vs low-engagement** videos  
- Clustering channels by engagement patterns  
- Time series modeling of trending volume per country  
- NLP analysis on titles, descriptions and tags  

---

# 📄 9. Requirements

The project depends on a minimal scientific Python stack:

```text
pandas
numpy
matplotlib
```

Full list and versions are provided in `requirements.txt`.

---

# 🙌 10. Author

**Tacdin Özmen**  
YouTube Trending Analysis – Data Science Portfolio Project
