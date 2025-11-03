import streamlit as st
import pandas as pd
import plotly.express as px
from PIL import Image

# ===== Page Config =====
st.set_page_config(page_title="Spotify Dashboard", layout="wide", initial_sidebar_state="collapsed")

# ===== Load Data =====
df = pd.read_csv("dataset.csv")
if 'release_date' in df.columns:
    df['release_year'] = pd.to_datetime(df['release_date'], errors='coerce').dt.year

# ===== Header =====
col1, col2 = st.columns([0.25, 0.75])
with col1:
    logo = Image.open("Spotify-Logo.png")  # ضعي صورة اللوجو هنا
    st.image(logo, width=200)  # حجم كبير
with col2:
    st.markdown(
        "<h1 style='text-align:center; color:#1DB954; font-family:Arial;'>Spotify Music Data Analysis Dashboard</h1>",
        unsafe_allow_html=True
    )

st.divider()

# ===== KPIs =====
col1, col2, col3 = st.columns(3)
col1.metric("🎵 Total Tracks", df['track_name'].nunique())
col2.metric("🎤 Total Artists", df['artists'].nunique())
col3.metric("⭐ Avg Popularity", round(df['popularity'].mean(), 2))

st.divider()

# ===== Top Genres Bar Chart =====
top_genres = df['track_genre'].value_counts().head(10).reset_index()
top_genres.columns = ['Genre', 'Count']
fig_genres = px.bar(
    top_genres, x='Count', y='Genre', orientation='h', text='Count',
    color='Genre', color_discrete_sequence=px.colors.sequential.Viridis,
    title="🎶 Top 10 Genres",
    height=500
)
fig_genres.update_layout(yaxis={'categoryorder': 'total ascending'})
st.plotly_chart(fig_genres, use_container_width=True)

# ===== Top Artists Bar Chart =====
top_artists = df.groupby('artists')['popularity'].mean().sort_values(ascending=False).head(10).reset_index()
top_artists.columns = ['Artist', 'Avg_Popularity']
fig_artists = px.bar(
    top_artists, x='Avg_Popularity', y='Artist', orientation='h', text='Avg_Popularity',
    color='Artist', color_discrete_sequence=px.colors.sequential.Magma,
    title="🌟 Top 10 Artists by Popularity",
    height=500
)
fig_artists.update_layout(yaxis={'categoryorder': 'total ascending'})
st.plotly_chart(fig_artists, use_container_width=True)

# ===== Feature Distributions (Histogram + Pie) =====
feature_options = ['danceability', 'energy', 'tempo']
st.subheader("🎧 Songs Feature Distributions")

for feature in feature_options:
    # Histogram
    fig_hist = px.histogram(
        df, x=feature, nbins=20,
        title=f"{feature.capitalize()} Distribution (Histogram)",
        color_discrete_sequence=['#1DB954'],
        marginal='box',
        height=450
    )
    st.plotly_chart(fig_hist, use_container_width=True)
    
    # Pie chart for distribution bins
    df[f'{feature}_bin'] = pd.cut(df[feature], bins=5)
    pie_data = df[f'{feature}_bin'].value_counts().reset_index()
    pie_data.columns = ['Range', 'Count']
    pie_data['Range'] = pie_data['Range'].astype(str)  # Fix JSON serialization

    fig_pie = px.pie(
        pie_data, names='Range', values='Count',
        title=f"{feature.capitalize()} Distribution (Pie)",
        color_discrete_sequence=px.colors.sequential.Plasma,
        height=450
    )
    st.plotly_chart(fig_pie, use_container_width=True)
