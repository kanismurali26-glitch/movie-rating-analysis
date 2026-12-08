# 🎬 Movie Rating Analysis

A complete, beginner-friendly Data Science project that analyzes movie ratings, audience popularity, genre performance, director rankings, and historical rating trends using **Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, and Streamlit**.

## 🎯 Project Objective
- Inspect and clean raw movie data (duplicates, missing values, inconsistent formatting).
- Identify the highest-rated movies (using IMDb-style Bayesian Weighted Rating) and most popular movies (by vote count).
- Compare genres, runtimes, and top directors.
- Analyze rating and production trends over time and feature correlations.
- Present insights through an interactive **Streamlit** dashboard and a **Jupyter Notebook**.

## 📁 Project Structure

```text
movie-rating-analysis/
├── .streamlit/
│   └── config.toml                 # Streamlit headless & telemetry config
├── data/
│   ├── raw_movies.csv              # Generated dataset with realistic data quirks
│   └── cleaned_movies.csv          # Cleaned & feature-engineered dataset
├── notebooks/
│   └── movie_rating_analysis.ipynb # Step-by-step exploratory analysis notebook
├── outputs/
│   ├── analysis_summary.txt        # Statistical & ranking summary report
│   └── charts/                     # Exported Matplotlib & Seaborn visualizations
├── src/
│   ├── __init__.py
│   ├── generate_dataset.py         # Generates realistic movie data
│   ├── data_cleaning.py            # Cleaning, imputation & Weighted Rating logic
│   └── analysis.py                 # EDA aggregations & chart generators
├── tests/
│   └── test_analysis.py            # Automated pytest verification suite
├── .gitignore
├── app.py                          # Interactive Streamlit dashboard
├── pyproject.toml                  # Pytest configuration
├── requirements.txt                # Required Python libraries
└── run_pipeline.py                 # End-to-end CLI pipeline runner
```

## 📊 Dataset Columns
- `Movie ID` — Unique movie identifier
- `Movie Title` — Title of the movie
- `Genre` — Primary genre (`Action`, `Drama`, `Comedy`, `Sci-Fi`, `Thriller`, `Animation`, `Romance`, `Horror`, `Adventure`, `Documentary`)
- `Release Year` — Year of release
- `User Rating` — Audience rating (`1.0` – `10.0`)
- `Number of Votes` — Total audience votes
- `Duration` — Runtime in minutes
- `Director` — Film director

## 🛠️ Technologies Used
`Python` · `Pandas` · `NumPy` · `Matplotlib` · `Seaborn` · `Streamlit` · `Jupyter Notebook` · `Pytest`

## 🚀 Quick Start

1. **Create and activate a virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the complete Data Science pipeline:**
   ```bash
   python run_pipeline.py
   ```

4. **Launch the interactive Streamlit dashboard:**
   ```bash
   streamlit run app.py
   ```

5. **Open the Jupyter Notebook:**
   ```bash
   jupyter notebook notebooks/movie_rating_analysis.ipynb
   ```

6. **Run automated tests:**
   ```bash
   pytest -v
   ```

## 📈 Sample Visualizations

![Genre Popularity and Ratings](outputs/charts/genre_popularity_and_ratings.png)
![Rating Trends Over Time](outputs/charts/rating_trends_over_time.png)
