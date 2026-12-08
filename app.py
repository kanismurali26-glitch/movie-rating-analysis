"""
app.py
------
Interactive Streamlit Dashboard for Movie Rating Analysis.
Run with: streamlit run app.py
"""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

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
    plot_rating_distribution,
    plot_genre_popularity_and_ratings,
    plot_rating_trends_over_time,
    plot_votes_vs_rating,
    plot_duration_by_genre,
    plot_correlation_heatmap,
    plot_top_directors,
)

# Page configuration must be the first Streamlit call
st.set_page_config(
    page_title="Movie Rating Analysis",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

PROJECT_ROOT = Path(__file__).resolve().parent
RAW_DATA_PATH = PROJECT_ROOT / "data" / "raw_movies.csv"
CLEANED_DATA_PATH = PROJECT_ROOT / "data" / "cleaned_movies.csv"


@st.cache_data
def load_project_data() -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    """
    Load raw and cleaned datasets. If they don't exist yet, generate and clean
    them automatically so the dashboard works out-of-the-box.
    """
    if not RAW_DATA_PATH.exists():
        generate_movie_dataset(output_path=RAW_DATA_PATH, num_movies=500, seed=42)

    raw_df = load_raw_data(RAW_DATA_PATH)
    cleaned_df, report = clean_movie_data(raw_df, save_path=CLEANED_DATA_PATH)
    return raw_df, cleaned_df, report


def main() -> None:
    st.title("🎬 Movie Rating Analysis Dashboard")
    st.markdown(
        "Explore movie ratings, audience popularity, genre performance, director rankings, "
        "and historical rating trends using **Python, Pandas, NumPy, Matplotlib, Seaborn, and Streamlit**."
    )

    raw_df, df, cleaning_report = load_project_data()

    # ------------------------------------------------------------------
    # Sidebar Filters
    # ------------------------------------------------------------------
    st.sidebar.header("🔍 Filter Movies")

    all_genres = sorted(df["Genre"].unique().tolist())
    selected_genres = st.sidebar.multiselect(
        "Select Genre(s)",
        options=all_genres,
        default=all_genres,
    )

    min_year, max_year = int(df["Release Year"].min()), int(df["Release Year"].max())
    year_range = st.sidebar.slider(
        "Release Year Range",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
    )

    min_rating = st.sidebar.slider(
        "Minimum User Rating",
        min_value=1.0,
        max_value=9.5,
        value=1.0,
        step=0.1,
    )

    min_votes = st.sidebar.number_input(
        "Minimum Number of Votes",
        min_value=0,
        max_value=int(df["Number of Votes"].max()),
        value=0,
        step=1000,
    )

    search_query = st.sidebar.text_input(
        "Search Movie Title or Director",
        placeholder="e.g., Nolan or Horizon",
    ).strip()

    # Apply filters
    filtered_df = df[
        (df["Genre"].isin(selected_genres))
        & (df["Release Year"].between(year_range[0], year_range[1]))
        & (df["User Rating"] >= min_rating)
        & (df["Number of Votes"] >= min_votes)
    ].copy()

    if search_query:
        mask = (
            filtered_df["Movie Title"].str.contains(search_query, case=False, na=False)
            | filtered_df["Director"].str.contains(search_query, case=False, na=False)
        )
        filtered_df = filtered_df[mask]

    if filtered_df.empty:
        st.warning("No movies match your current filter criteria. Try relaxing the filters in the sidebar.")
        return

    # ------------------------------------------------------------------
    # KPI Summary Row
    # ------------------------------------------------------------------
    stats = get_summary_statistics(filtered_df)
    kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
    kpi1.metric("Total Movies", f"{stats['total_movies']:,}")
    kpi2.metric("Average Rating", f"{stats['avg_rating']} / 10")
    kpi3.metric("Total Votes", f"{stats['total_votes']:,}")
    kpi4.metric("Avg Duration", f"{stats['avg_duration']} min")
    kpi5.metric("Top Rated Genre", stats["highest_rated_genre"])

    st.divider()

    # ------------------------------------------------------------------
    # Dashboard Tabs
    # ------------------------------------------------------------------
    tab1, tab2, tab3, tab4 = st.tabs([
        "🏆 Top Movies & Explorer",
        "🎭 Genres & Directors",
        "📈 Trends & Correlations",
        "🧹 Data Quality Report",
    ])

    # Tab 1: Top Movies & Explorer
    with tab1:
        col_left, col_right = st.columns(2)

        with col_left:
            st.subheader("⭐ Top 10 Highest-Rated Movies")
            ranking_mode = st.radio(
                "Rank by:",
                options=["Weighted Rating (Fair)", "Raw User Rating"],
                horizontal=True,
            )
            top_rated = get_top_rated_movies(
                filtered_df,
                min_votes=min_votes,
                top_n=10,
                by_weighted=(ranking_mode == "Weighted Rating (Fair)"),
            )
            st.dataframe(top_rated, width="stretch", hide_index=True)

        with col_right:
            st.subheader("🔥 Top 10 Most Popular Movies (Votes)")
            most_popular = get_most_popular_movies(filtered_df, top_n=10)
            st.dataframe(most_popular, width="stretch", hide_index=True)

        st.subheader("📊 Distribution of User Ratings")
        fig_dist = plot_rating_distribution(filtered_df)
        st.pyplot(fig_dist)
        plt.close(fig_dist)

        st.subheader("📋 Filtered Movie Dataset")
        st.dataframe(filtered_df, width="stretch", hide_index=True)
        csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download Filtered Data (CSV)",
            data=csv_bytes,
            file_name="filtered_movies.csv",
            mime="text/csv",
        )

    # Tab 2: Genres & Directors
    with tab2:
        st.subheader("🎭 Genre Popularity & Average Ratings")
        fig_genre = plot_genre_popularity_and_ratings(filtered_df)
        st.pyplot(fig_genre)
        plt.close(fig_genre)

        col_g1, col_g2 = st.columns([1.1, 1])
        with col_g1:
            st.subheader("📑 Genre Statistics Table")
            st.dataframe(analyze_genres(filtered_df), width="stretch", hide_index=True)

        with col_g2:
            st.subheader("⏱️ Duration Distribution by Genre")
            fig_dur = plot_duration_by_genre(filtered_df)
            st.pyplot(fig_dur)
            plt.close(fig_dur)

        st.subheader("🎬 Top Directors Leaderboard")
        min_dir_movies = st.slider("Minimum Movies Directed", min_value=1, max_value=10, value=3)
        fig_dir = plot_top_directors(filtered_df, min_movies=min_dir_movies, top_n=10)
        st.pyplot(fig_dir)
        plt.close(fig_dir)
        st.dataframe(analyze_directors(filtered_df, min_movies=min_dir_movies, top_n=15), width="stretch", hide_index=True)

    # Tab 3: Trends & Correlations
    with tab3:
        st.subheader("📅 Rating & Release Trends Over Time")
        fig_trends = plot_rating_trends_over_time(filtered_df)
        st.pyplot(fig_trends)
        plt.close(fig_trends)

        col_t1, col_t2 = st.columns([1.3, 1])
        with col_t1:
            st.subheader("💬 Audience Popularity (Votes) vs. User Rating")
            fig_scatter = plot_votes_vs_rating(filtered_df)
            st.pyplot(fig_scatter)
            plt.close(fig_scatter)

        with col_t2:
            st.subheader("🔗 Feature Correlation Matrix")
            fig_corr = plot_correlation_heatmap(filtered_df)
            st.pyplot(fig_corr)
            plt.close(fig_corr)
            st.dataframe(compute_correlations(filtered_df), width="stretch")

        st.subheader("🗓️ Decade-by-Decade Summary")
        st.dataframe(analyze_decade_trends(filtered_df), width="stretch", hide_index=True)

    # Tab 4: Data Quality Report
    with tab4:
        st.subheader("🧹 Data Cleaning Summary")
        raw_info = inspect_data(raw_df)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Raw Rows", cleaning_report["raw_rows"])
        c2.metric("Cleaned Rows", cleaning_report["cleaned_rows"])
        c3.metric("Duplicates Removed", cleaning_report["duplicates_removed"])
        c4.metric("Durations Imputed", cleaning_report["durations_imputed"])

        st.markdown(
            f"""
            **What was cleaned in Stage 2?**
            - **Whitespace & Genre Casing**: Stripped extra whitespace and standardized genre capitalization (e.g., `"  sci-fi "` → `"Sci-Fi"`).
            - **Duplicate Removal**: Removed **{cleaning_report['duplicates_removed']}** duplicate records.
            - **Missing Target Values**: Dropped **{cleaning_report['rows_dropped_missing_rating']}** rows missing `User Rating`.
            - **Missing Duration Imputation**: Imputed **{cleaning_report['durations_imputed']}** missing `Duration` values using each genre's median runtime.
            - **Feature Engineering**: Added `Decade`, `Rating Category`, and `Weighted Rating` (Bayesian IMDb formula).
            - **Remaining Missing Values**: `{cleaning_report['cleaned_missing_total']}` (Raw had `{raw_info['total_missing']}`).
            """
        )

        with st.expander("Preview Raw Dataset (First 15 Rows)"):
            st.dataframe(raw_df.head(15), width="stretch")

        with st.expander("Preview Cleaned Dataset (First 15 Rows)"):
            st.dataframe(df.head(15), width="stretch")


if __name__ == "__main__":
    main()
