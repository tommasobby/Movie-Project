import streamlit as st
import pandas as pd

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="🎬 Movie Explorer",
    page_icon="🎬",
    layout="wide",
)

# ── Load data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("movies_clean.csv")
    return df

df = load_data()

# ── Extract all unique genres ─────────────────────────────────────────────────
all_genres = sorted(
    set(
        genre
        for genres in df["genres"].dropna()
        for genre in genres.split("|")
        if genre != "(no genres listed)"
    )
)

# ── UI ────────────────────────────────────────────────────────────────────────
st.title("🎬 Movie Explorer")
st.markdown("Browse movies by genre using the selector below.")

st.divider()

selected_genre = st.selectbox(
    label="Select a genre",
    options=all_genres,
    index=0,
)

# ── Filter: exact genre match only (not substring) ───────────────────────────
filtered = df[
    df["genres"].apply(
        lambda x: selected_genre in x.split("|") if pd.notna(x) else False
    )
].reset_index(drop=True)

# ── Results ───────────────────────────────────────────────────────────────────
st.subheader(f"🎞️ {selected_genre} movies — {len(filtered)} found")

display_df = filtered[["Title", "Year", "genres"]].copy()
display_df.columns = ["Title", "Year", "Genres"]
display_df["Year"] = display_df["Year"].astype("Int64")  # shows as integer, not float

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True,
)
