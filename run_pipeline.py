"""
run_pipeline.py
---------------
Main entry-point script for the Movie Rating Analysis project.
Runs all Data Science stages sequentially:
    Stage 1: Generate the raw movie dataset
    Stage 2: Inspect and clean the dataset
    Stage 3: Perform statistical & exploratory data analysis
    Stage 4: Generate and export Matplotlib/Seaborn visualizations
"""

from pathlib import Path
from src.generate_dataset import generate_movie_dataset
from src.data_cleaning import load_raw_data, inspect_data, clean_movie_data
from src.analysis import (
    get_summary_statistics,
    get_top_rated_movies,
    get_most_popular_movies,
    analyze_genres,
    analyze_decade_trends,
    analyze_directors,
    compute_correlations,
    generate_all_charts,
)


def main() -> None:
    project_root = Path(__file__).resolve().parent
    raw_path = project_root / "data" / "raw_movies.csv"
    cleaned_path = project_root / "data" / "cleaned_movies.csv"
    charts_dir = project_root / "outputs" / "charts"
    summary_path = project_root / "outputs" / "analysis_summary.txt"

    print("=" * 65)
    print("MOVIE RATING ANALYSIS - DATA SCIENCE PIPELINE")
    print("=" * 65)

    # Stage 1: Generate Dataset
    print("\n[Stage 1/4] Generating realistic movie dataset...")
    generate_movie_dataset(output_path=raw_path, num_movies=500, seed=42)
    raw_df = load_raw_data(raw_path)
    raw_info = inspect_data(raw_df)
    print(f"  - Raw dataset saved to: {raw_path}")
    print(f"  - Rows: {raw_info['rows']}, Columns: {raw_info['columns']}")
    print(f"  - Duplicate rows detected: {raw_info['duplicate_rows']}")
    print(f"  - Missing values detected: {raw_info['missing_values']}")

    # Stage 2: Clean & Preprocess Data
    print("\n[Stage 2/4] Cleaning and preprocessing data...")
    cleaned_df, clean_report = clean_movie_data(raw_df, save_path=cleaned_path)
    print(f"  - Cleaned dataset saved to: {cleaned_path}")
    print(f"  - Duplicates removed: {clean_report['duplicates_removed']}")
    print(f"  - Rows dropped (missing target rating): {clean_report['rows_dropped_missing_rating']}")
    print(f"  - Durations imputed (genre median): {clean_report['durations_imputed']}")
    print(f"  - Final clean rows: {clean_report['cleaned_rows']} (Missing values: {clean_report['cleaned_missing_total']})")

    # Stage 3: Exploratory Data Analysis
    print("\n[Stage 3/4] Running exploratory data analysis...")
    stats = get_summary_statistics(cleaned_df)
    top_rated = get_top_rated_movies(cleaned_df, min_votes=5000, top_n=10)
    most_popular = get_most_popular_movies(cleaned_df, top_n=10)
    genre_summary = analyze_genres(cleaned_df)
    decade_summary = analyze_decade_trends(cleaned_df)
    top_directors = analyze_directors(cleaned_df, min_movies=3, top_n=10)
    corr_matrix = compute_correlations(cleaned_df)

    report_lines = [
        "MOVIE RATING ANALYSIS - SUMMARY REPORT",
        "=" * 65,
        f"Total Movies Analyzed : {stats['total_movies']}",
        f"Release Year Span     : {stats['year_min']} - {stats['year_max']}",
        f"Unique Genres         : {stats['unique_genres']}",
        f"Unique Directors      : {stats['unique_directors']}",
        f"Average User Rating   : {stats['avg_rating']} (Median: {stats['median_rating']}, Std: {stats['std_rating']})",
        f"Rating Range          : {stats['min_rating']} - {stats['max_rating']}",
        f"Total Audience Votes  : {stats['total_votes']:,} (Median per movie: {stats['median_votes']:,})",
        f"Average Duration      : {stats['avg_duration']} minutes",
        f"Highest-Rated Genre   : {stats['highest_rated_genre']}",
        f"Most Common Genre     : {stats['most_common_genre']}",
        "",
        "TOP 10 HIGHEST-RATED MOVIES (Weighted Rating, Min 5,000 Votes):",
        top_rated[["Movie Title", "Genre", "Release Year", "User Rating", "Weighted Rating", "Number of Votes", "Director"]].to_string(index=False),
        "",
        "TOP 10 MOST POPULAR MOVIES (By Number of Votes):",
        most_popular[["Movie Title", "Genre", "Release Year", "User Rating", "Number of Votes", "Director"]].to_string(index=False),
        "",
        "GENRE PERFORMANCE SUMMARY:",
        genre_summary.to_string(index=False),
        "",
        "DECADE TRENDS:",
        decade_summary.to_string(index=False),
        "",
        "TOP 10 DIRECTORS (Min 3 Movies):",
        top_directors.to_string(index=False),
        "",
        "CORRELATION MATRIX:",
        corr_matrix.to_string(),
        "",
    ]
    report_text = "\n".join(report_lines)
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(report_text, encoding="utf-8")
    print(f"  - Summary report saved to: {summary_path}")

    # Stage 4: Generate Visualizations
    print("\n[Stage 4/4] Generating Matplotlib & Seaborn charts...")
    saved_charts = generate_all_charts(cleaned_df, output_dir=charts_dir)
    for chart in saved_charts:
        print(f"  - Saved chart: {chart}")

    print("\nPipeline completed successfully!")
    print(f"To launch the interactive dashboard, run:\n  streamlit run app.py")


if __name__ == "__main__":
    main()
