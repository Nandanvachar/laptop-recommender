import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from engine.recommender import get_recommendations
from utils.helpers import format_inr, render_stars, get_color_for_score

# Set page config
st.set_page_config(page_title="Smart Laptop Recommender", page_icon="💻", layout="wide")

# Load data
@st.cache_data
def load_data():
    try:
        return pd.read_csv('data/laptops.csv')
    except FileNotFoundError:
        st.error("Dataset not found. Please run generate_data.py first.")
        return pd.DataFrame()

df = load_data()

# App Header
st.title("💻 Smart Laptop Recommender")
st.markdown("### Find your perfect machine based on real-world scores and performance metrics.")

if df.empty:
    st.stop()

# Sidebar Inputs
st.sidebar.header("🎯 Your Requirements")

budget = st.sidebar.slider("Budget Range (₹)", min_value=20000, max_value=250000, value=(40000, 150000), step=5000)
use_case = st.sidebar.selectbox("Primary Use Case", ["All", "Student", "Office", "Gaming", "Creative", "Business"])
min_ram = st.sidebar.selectbox("Minimum RAM", ["Any", "8GB", "16GB", "32GB"])
min_battery = st.sidebar.slider("Min Battery Backup (hrs)", min_value=3, max_value=14, value=5)
display_prefs = st.sidebar.multiselect("Preferred Display Type", ["TN", "IPS", "OLED", "AMOLED"], default=["IPS", "OLED", "AMOLED"])
sort_by = st.sidebar.selectbox("Sort By", ["Best Match", "Price Low-High", "Performance", "Battery"])

# Process recommendations
recs = get_recommendations(df, budget[0], budget[1], use_case, min_ram, min_battery, display_prefs, sort_by)

# Highlight Banner
if use_case != 'All' and len(recs) > 0:
    st.success(f"🌟 Best for {use_case} users under {format_inr(budget[1])}!")

# Main Content
if len(recs) == 0:
    st.warning("No laptops found matching your criteria. Try adjusting your filters.")
else:
    # Top 10 Chart
    st.subheader("📊 Top Recommendations Overview")
    col1, col2 = st.columns(2)
    
    with col1:
        top_10 = recs.head(10)
        fig_bar = px.bar(
            top_10, x='model', y='final_score', color='final_score',
            labels={'model': 'Laptop', 'final_score': 'Final Score'},
            title="Top 10 Laptops by Final Score",
            color_continuous_scale="Viridis"
        )
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with col2:
        fig_scatter = px.scatter(
            recs, x='price_inr', y='perf_score', color='use_case',
            hover_data=['brand', 'model'],
            labels={'price_inr': 'Price (₹)', 'perf_score': 'Performance Score', 'use_case': 'Use Case'},
            title="Price vs Performance"
        )
        st.plotly_chart(fig_scatter, use_container_width=True)

    # Detailed Cards
    st.subheader("🥇 Top Picks")
    for i, (_, row) in enumerate(recs.iterrows()):
        rank = i + 1
        with st.container():
            st.markdown(f"### #{rank} - {row['brand']} {row['model']} ({row['year']})")
            
            c1, c2, c3, c4 = st.columns([2, 1, 1, 1])
            with c1:
                st.markdown(f"**Price:** {format_inr(row['price_inr'])}")
                st.markdown(f"**Tags:** `{row['use_case']}`")
            with c2:
                st.metric("Final Score", f"{row['final_score']}/100", delta_color="off")
            with c3:
                st.markdown(f"**Reviews:** {render_stars(row['user_review_score'])} / YT: {row['youtuber_score']}")
            with c4:
                st.markdown(f"**Weight:** {row['weight_kg']}kg")
                
            # Specs Row
            st.markdown(f"**Specs:** {row['ram_gb']}GB RAM | {row['storage_gb']}GB {row['storage_type']} | {row['processor']} | {row['display_size_inch']}\" {row['display_type']} {row['refresh_rate_hz']}Hz")
            st.markdown(f"**Battery:** {row['battery_wh']}Wh ({row['real_battery_backup_hrs']} hrs real backup)")
            
            # Score Bars
            sc1, sc2, sc3, sc4, sc5 = st.columns(5)
            with sc1:
                st.caption("Performance")
                st.progress(int(row['perf_score']))
            with sc2:
                st.caption("Display")
                st.progress(int(row['disp_score']))
            with sc3:
                st.caption("Battery")
                st.progress(int(row['batt_score']))
            with sc4:
                st.caption("Value")
                st.progress(int(row['val_score']))
            with sc5:
                st.caption("Trust")
                st.progress(int(row['trst_score']))
                
            with st.expander("Why this laptop?"):
                st.write(f"- **Performance:** Scored {row['perf_score']}/100 due to its {row['processor']} and {row['ram_gb']}GB RAM.")
                st.write(f"- **Display:** Scored {row['disp_score']}/100 thanks to the {row['display_type']} panel running at {row['refresh_rate_hz']}Hz.")
                st.write(f"- **Battery:** Excellent real-world backup of {row['real_battery_backup_hrs']} hours.")
                st.write(f"- **Value:** Offers a value score of {row['val_score']}/100 given its performance relative to price.")
            
            st.markdown("---")

    # Comparison Table
    if len(recs) >= 3:
        st.subheader("🆚 Top 3 Comparison")
        top3 = recs.head(3)[['brand', 'model', 'price_inr', 'processor', 'ram_gb', 'storage_gb', 'display_type', 'real_battery_backup_hrs', 'final_score']]
        top3['price_inr'] = top3['price_inr'].apply(format_inr)
        st.dataframe(top3.set_index('model'), use_container_width=True)

