import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Global Socio-Economic Risk Analysis", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Premium KPI Cards */
div[data-testid="stMetricValue"] {
    font-size: 2.2rem !important;
    font-weight: 800;
    color: #0ea5e9;
}

div[data-testid="stMetricLabel"] {
    font-size: 1.1rem !important;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 1px;
}

/* Container for metric */
div[data-testid="metric-container"] {
    background: linear-gradient(145deg, #1e293b, #0f172a);
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 10px 15px -3px rgba(0,0,0,0.4);
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

div[data-testid="metric-container"]:hover {
    transform: translateY(-8px);
    box-shadow: 0 20px 25px -5px rgba(14, 165, 233, 0.3);
    border-color: #0ea5e9;
}

/* Header typography */
h1 {
    background: -webkit-linear-gradient(45deg, #38bdf8, #818cf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800 !important;
}

</style>
""", unsafe_allow_html=True)

# Database connection dynamically resolved
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'database.sqlite')

@st.cache_data
def load_data(query, params=()):
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql(query, conn, params=params)

# --- Sidebar Filters ---
st.sidebar.markdown("## ⚙️ Filter Dashboard")

# Get ranges for sliders
try:
    ranges = load_data("SELECT MIN(income) as min_inc, MAX(income) as max_inc, MIN(inflation) as min_inf, MAX(inflation) as max_inf, MIN(total_fer) as min_fer, MAX(total_fer) as max_fer FROM country_stats").iloc[0]
except Exception as e:
    st.error("Could not connect to database. Please make sure the data processing script has run successfully.")
    st.stop()


# UI Filters
segments = load_data("SELECT DISTINCT segment FROM country_stats")['segment'].tolist()
selected_segments = st.sidebar.multiselect("📌 Select Segment(s)", options=segments, default=segments)

st.sidebar.markdown("---")
st.sidebar.markdown("### Economic Metrics")
income_range = st.sidebar.slider("💰 Income Range", float(ranges['min_inc']), float(ranges['max_inc']), (float(ranges['min_inc']), float(ranges['max_inc'])))
inflation_range = st.sidebar.slider("📈 Inflation Range", float(ranges['min_inf']), float(ranges['max_inf']), (float(ranges['min_inf']), float(ranges['max_inf'])))

st.sidebar.markdown("---")
st.sidebar.markdown("### Demographic Metrics")
fertility_range = st.sidebar.slider("👶 Fertility Rate", float(ranges['min_fer']), float(ranges['max_fer']), (float(ranges['min_fer']), float(ranges['max_fer'])))

# Build SQL condition string
if not selected_segments:
    st.warning("Please select at least one segment.")
    st.stop()

placeholders = ','.join('?' * len(selected_segments))
base_query = f"""
    SELECT * FROM country_stats 
    WHERE segment IN ({placeholders})
    AND income BETWEEN ? AND ?
    AND inflation BETWEEN ? AND ?
    AND total_fer BETWEEN ? AND ?
"""
params = tuple(selected_segments) + (income_range[0], income_range[1], inflation_range[0], inflation_range[1], fertility_range[0], fertility_range[1])

df_filtered = load_data(base_query, params)

st.title("🌍 Global Socio-Economic Risk Analytics")
st.markdown("Analyze country-level socio-economic data to identify high-risk regions and support strategic development initiatives.")

# Setup Tabs
tab1, tab2, tab3 = st.tabs(["🌐 Global Overview", "🏥 Health & Economic Risk", "📊 Segmentation Insights"])

# Dark theme for Plotly charts to match Streamlit dark mode seamlessly
colors = px.colors.qualitative.Pastel

with tab1:
    st.markdown("### Key Performance Indicators")
    
    # KPIs using SQL aggregations
    kpi1_query = f"SELECT AVG(income) as avg_inc, AVG(life_expec) as avg_exp, AVG(child_mort) as avg_mort FROM country_stats WHERE segment IN ({placeholders}) AND income BETWEEN ? AND ? AND inflation BETWEEN ? AND ? AND total_fer BETWEEN ? AND ?"
    kpi1_val = load_data(kpi1_query, params).iloc[0]
    
    # Total High Risk Countries
    hr_params = tuple([s for s in selected_segments if s == 'High Risk Country']) + (income_range[0], income_range[1], inflation_range[0], inflation_range[1], fertility_range[0], fertility_range[1])
    hr_placeholders = ','.join('?' * len([s for s in selected_segments if s == 'High Risk Country']))
    hr_count = 0
    if hr_placeholders:
        hr_query = f"SELECT COUNT(*) as count FROM country_stats WHERE segment IN ({hr_placeholders}) AND income BETWEEN ? AND ? AND inflation BETWEEN ? AND ? AND total_fer BETWEEN ? AND ?"
        hr_count = load_data(hr_query, hr_params).iloc[0]['count']
    
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Avg Income", f"${kpi1_val['avg_inc']:,.0f}")
    c2.metric("Avg Life Expectancy", f"{kpi1_val['avg_exp']:.1f} Yrs")
    c3.metric("Avg Child Mortality", f"{kpi1_val['avg_mort']:.1f} / 1k")
    c4.metric("Total High-Risk", int(hr_count))
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("### World Map by Segment")
    if not df_filtered.empty:
        fig_map = px.choropleth(df_filtered, locations="country", locationmode="country names", 
                                color="segment", hover_name="country",
                                color_discrete_sequence=colors,
                                template="plotly_dark")
        fig_map.update_layout(margin={"r":0,"t":0,"l":0,"b":0}, geo=dict(bgcolor='rgba(0,0,0,0)'))
        st.plotly_chart(fig_map, use_container_width=True)
    
    st.markdown("### Income vs Life Expectancy")
    if not df_filtered.empty:
        fig_scatter = px.scatter(df_filtered, x="income", y="life_expec", color="segment",
                                hover_name="country", size="gdpp", log_x=True,
                                color_discrete_sequence=colors, template="plotly_dark")
        fig_scatter.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_scatter, use_container_width=True)

with tab2:
    if not df_filtered.empty:
        c1, c2 = st.columns(2)
        
        with c1:
            st.markdown("### Child Mortality by Country")
            cm_df = df_filtered.sort_values(by="child_mort", ascending=False).head(20)
            fig_cm = px.bar(cm_df, x="child_mort", y="country", orientation='h', color="segment",
                            color_discrete_sequence=colors, template="plotly_dark")
            fig_cm.update_layout(yaxis={'categoryorder':'total ascending'}, paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_cm, use_container_width=True)
            
            st.markdown("### Top Inflation Exceptions")
            inf_df = df_filtered.sort_values(by="inflation", ascending=False).head(20)
            fig_inf = px.bar(inf_df, x="country", y="inflation", color="segment",
                             color_discrete_sequence=colors, template="plotly_dark")
            fig_inf.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_inf, use_container_width=True)
            
        with c2:
            st.markdown("### Health Exp vs Mortality")
            fig_hm = px.scatter(df_filtered, x="health", y="child_mort", color="segment", size="income", hover_name="country",
                                color_discrete_sequence=colors, template="plotly_dark")
            fig_hm.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_hm, use_container_width=True)
            
            st.markdown("### GDP vs Fertility Rate")
            fig_fg = px.scatter(df_filtered, x="gdpp", y="total_fer", color="segment", log_x=True, hover_name="country",
                                color_discrete_sequence=colors, template="plotly_dark")
            fig_fg.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_fg, use_container_width=True)

with tab3:
    if not df_filtered.empty:
        st.markdown("### Distribution Across Segments")
        fig_pie = px.pie(df_filtered, names='segment', hole=0.4,
                         color_discrete_sequence=colors, template="plotly_dark")
        fig_pie.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_pie, use_container_width=True)
        
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("### Income Distribution")
            fig_box_inc = px.box(df_filtered, x="segment", y="income", color="segment",
                                 color_discrete_sequence=colors, template="plotly_dark")
            fig_box_inc.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_box_inc, use_container_width=True)
            
        with c2:
            st.markdown("### GDP Distribution")
            fig_box_gdp = px.box(df_filtered, x="segment", y="gdpp", color="segment", log_y=True,
                                 color_discrete_sequence=colors, template="plotly_dark")
            fig_box_gdp.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
            st.plotly_chart(fig_box_gdp, use_container_width=True)
