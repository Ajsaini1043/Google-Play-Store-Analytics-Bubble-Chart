import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import pytz

# Page Config
st.set_page_config(page_title="Google Play App Analytics", layout="wide", initial_sidebar_state="expanded")

# Premium Modern Dark Aesthetic CSS Injection
st.markdown("""
    <style>
    /* Main Background - Modern Slate Dark */
    .stApp {
        background: linear-gradient(135deg, #0b0f19 0%, #111827 100%);
        color: #f3f4f6;
        font-family: 'Inter', sans-serif;
    }
    
    /* Sidebar Aesthetics */
    section[data-testid="stSidebar"] {
        background-color: #111827 !important;
        border-right: 1px solid #1f2937;
    }

    /* Tab Buttons - Distinct Pill Style (Fixes mixing issue) */
    div[data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #1f2937;
        padding: 8px 12px;
        border-radius: 12px;
        border: 1px solid #374151;
        margin-bottom: 20px;
    }

    button[data-baseweb="tab"] {
        background-color: #111827 !important;
        color: #9ca3af !important;
        border-radius: 8px !important;
        padding: 8px 16px !important;
        border: 1px solid #374151 !important;
        font-weight: 600 !important;
        transition: all 0.3s ease;
    }

    button[data-baseweb="tab"]:hover {
        color: #38bdf8 !important;
        border-color: #38bdf8 !important;
    }

    button[aria-selected="true"] {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%) !important;
        color: #ffffff !important;
        border: 1px solid #60a5fa !important;
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
    }

    /* Content Card Container Styling */
    .card-box {
        background-color: #1f2937;
        border: 1px solid #374151;
        border-radius: 16px;
        padding: 20px;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3);
        margin-bottom: 20px;
    }

    /* Streamlit Alert Box Styling */
    .stAlert {
        border-radius: 12px;
        background-color: #1e293b;
        border: 1px solid #334155;
    }

    /* Header Accent */
    h1 {
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800 !important;
    }
    h3 {
        color: #f3f4f6 !important;
        font-weight: 600 !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📱 Google Play App Analytics Dashboard")
st.markdown("<p style='color: #9ca3af; margin-top: -15px;'>Real-time metrics, dynamic filtering & global insights</p>", unsafe_allow_html=True)

# IST Time Check Utility
ist = pytz.timezone('Asia/Kolkata')
now = datetime.now(ist)
current_hour = now.hour
st.sidebar.markdown(f"### ⏰ IST Time Tracker")
st.sidebar.info(f"**Current IST:** {now.strftime('%I:%M:%S %p IST')}")

def is_time_between(start_hour, end_hour):
    return start_hour <= current_hour < end_hour

def show_time_restriction_msg(chart_name, start_time, end_time):
    st.warning(f"🔒 **{chart_name}** is currently locked. Active window: **{start_time}** to **{end_time} IST**.")

# Dataset Generator
@st.cache_data
def load_data():
    np.random.seed(42)
    n = 1200
    
    categories = ['Game', 'Beauty', 'Business', 'Comics', 'Communication', 'Dating', 'Entertainment', 'Social', 'Events',
                  'Travel & Local', 'Productivity', 'Photography', 'Education', 'Books & Reference', 'Tools']
    
    app_names = [f"App_{i}" if i % 5 != 0 else f"Game Zone {i}" for i in range(n)]
    app_names[0] = "Super Analytics"
    app_names[1] = "Xtreme Mobile"
    app_names[2] = "App 2026"

    data = {
        'App': np.random.choice(app_names, n),
        'Category': np.random.choice(categories, n),
        'Rating': np.random.uniform(3.0, 5.0, n).round(1),
        'Reviews': np.random.randint(100, 50000, n),
        'Size': np.random.uniform(5, 100, n).round(1),
        'Installs': np.random.choice([1000, 5000, 10000, 50000, 100000, 500000, 1000000, 5000000], n),
        'Type': np.random.choice(['Free', 'Paid'], n, p=[0.8, 0.2]),
        'Price': np.random.uniform(0.99, 19.99, n).round(2),
        'Content Rating': np.random.choice(['Everyone', 'Teen', 'Everyone 10+'], n),
        'Sentiment_Subjectivity': np.random.uniform(0.1, 0.9, n).round(2),
        'Android Ver': np.random.choice(['4.0.3 and up', '4.1 and up', '5.0 and up', '3.0 and up'], n),
        'Last Updated': np.random.choice(pd.date_range('2026-01-01', '2026-01-31'), n)
    }
    df = pd.DataFrame(data)
    df.loc[df['Type'] == 'Free', 'Price'] = 0.0
    df['Revenue'] = df['Installs'] * df['Price']
    df['Android_Numeric'] = df['Android Ver'].str.extract(r'(\d+\.\d+)').astype(float).fillna(4.0)
    return df

df = load_data()

# Plotly Aesthetic Layout Helper
def apply_aesthetic_theme(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#e5e7eb'),
        title_font=dict(size=16, color='#f3f4f6'),
        legend=dict(bg_color='rgba(31, 41, 55, 0.8)', bordercolor='#374151', borderwidth=1),
        margin=dict(l=20, r=20, t=50, b=20)
    )
    return fig

# Tabs for 6 Visualizations
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "1. Bubble Chart", 
    "2. Choropleth Map", 
    "3. Time Series Line", 
    "4. Stacked Area", 
    "5. Grouped Bar", 
    "6. Dual-Axis"
])

# 1. BUBBLE CHART
with tab1:
    st.subheader("1. Bubble Chart: App Size vs Rating")
    if is_time_between(17, 19):
        target_cats = ['Game', 'Beauty', 'Business', 'Comics', 'Communication', 'Dating', 'Entertainment', 'Social', 'Events']
        f1 = df[
            (df['Rating'] > 3.5) &
            (df['Category'].isin(target_cats)) &
            (df['Reviews'] > 500) &
            (~df['App'].str.contains('S', case=True, na=False)) &
            (df['Sentiment_Subjectivity'] > 0.5) &
            (df['Installs'] > 50000)
        ].copy()

        trans = {'Beauty': 'Beauty (सौंदर्य)', 'Business': 'Business (வணிகம்)', 'Dating': 'Dating (Deutsch)'}
        f1['Category_Display'] = f1['Category'].replace(trans)
        color_map = {cat: '#FF69B4' if 'Game' in cat else px.colors.qualitative.Pastel[i%10] for i, cat in enumerate(f1['Category_Display'].unique())}

        fig1 = px.scatter(
            f1, x='Size', y='Rating', size='Installs', color='Category_Display',
            hover_name='App', title="App Size vs Rating (Game Highlighted in Pink)",
            color_discrete_map=color_map, size_max=50
        )
        st.plotly_chart(apply_aesthetic_theme(fig1), use_container_width=True)
    else:
        show_time_restriction_msg("Bubble Chart", "5 PM", "7 PM")

# 2. CHOROPLETH MAP
with tab2:
    st.subheader("2. Interactive Choropleth Map: Global Installs")
    if is_time_between(18, 20):
        country_data = pd.DataFrame({
            'Country': ['USA', 'IND', 'BRA', 'DEU', 'GBR', 'FRA', 'JPN', 'CAN', 'AUS'],
            'Category': np.random.choice(df['Category'].unique(), 9),
            'Installs': [5000000, 1200000, 800000, 1500000, 950000, 2000000, 400000, 1100000, 700000]
        })
        valid_cats = [c for c in country_data['Category'].unique() if not c.startswith(('A', 'C', 'G', 'S'))]
        f2 = country_data[country_data['Category'].isin(valid_cats)]
        top5 = f2.groupby('Category')['Installs'].sum().nlargest(5).index
        f2 = f2[f2['Category'].isin(top5)]

        fig2 = px.choropleth(
            f2, locations="Country", color="Installs",
            hover_name="Category", color_continuous_scale="Plasma",
            title="Global Installs Distribution (Top 5 Categories)"
        )
        st.plotly_chart(apply_aesthetic_theme(fig2), use_container_width=True)
    else:
        show_time_restriction_msg("Choropleth Map", "6 PM", "8 PM")

# 3. TIME SERIES LINE CHART
with tab3:
    st.subheader("3. Time Series Line Chart: Monthly Trends")
    if is_time_between(18, 21):
        f3 = df[
            (df['Reviews'] > 500) &
            (~df['App'].str.startswith(('X', 'Y', 'Z'), na=False)) &
            (df['Category'].str.startswith(('E', 'C', 'B'), na=False)) &
            (~df['App'].str.contains('S', case=True, na=False))
        ].copy()

        trans = {'Beauty': 'Beauty (सौंदर्य)', 'Business': 'Business (வணிகம்)', 'Dating': 'Dating (Deutsch)'}
        f3['Category_Display'] = f3['Category'].replace(trans)

        dates = pd.date_range('2026-01-01', periods=6, freq='ME')
        ts_data = []
        for d in dates:
            for cat in f3['Category_Display'].unique():
                ts_data.append({'Date': d, 'Category': cat, 'Installs': np.random.randint(50000, 200000)})
        df_ts = pd.DataFrame(ts_data)

        fig3 = px.line(df_ts, x='Date', y='Installs', color='Category', title="Monthly Install Trends", color_discrete_sequence=px.colors.qualitative.Vivid)
        st.plotly_chart(apply_aesthetic_theme(fig3), use_container_width=True)
    else:
        show_time_restriction_msg("Time Series Line Chart", "6 PM", "9 PM")

# 4. STACKED AREA CHART
with tab4:
    st.subheader("4. Stacked Area Chart: Cumulative Installs")
    if is_time_between(16, 18):
        f4 = df[
            (df['Rating'] >= 4.2) &
            (~df['App'].str.contains(r'\d', regex=True, na=False)) &
            (df['Category'].str.startswith(('T', 'P'), na=False)) &
            (df['Reviews'] > 1000) &
            (df['Size'].between(20, 80))
        ].copy()

        trans4 = {'Travel & Local': 'Travel & Local (Français)', 'Productivity': 'Productivity (Español)', 'Photography': 'Photography (日本語)'}
        f4['Category_Display'] = f4['Category'].replace(trans4)

        dates = pd.date_range('2026-01-01', periods=6, freq='ME')
        area_data = []
        for d in dates:
            for cat in f4['Category_Display'].unique():
                area_data.append({'Date': d, 'Category': cat, 'Installs': np.random.randint(20000, 100000)})
        df_area = pd.DataFrame(area_data)

        fig4 = px.area(df_area, x='Date', y='Installs', color='Category', title="Cumulative Installs over Time", color_discrete_sequence=px.colors.qualitative.Teal)
        st.plotly_chart(apply_aesthetic_theme(fig4), use_container_width=True)
    else:
        show_time_restriction_msg("Stacked Area Chart", "4 PM", "6 PM")

# 5. GROUPED BAR CHART
with tab5:
    st.subheader("5. Grouped Bar Chart: Rating vs Review Volume")
    if is_time_between(15, 17):
        f5 = df[
            (df['Rating'] >= 4.0) &
            (df['Size'] >= 10) &
            (df['Last Updated'].dt.month == 1)
        ].copy()

        top10_cats = f5.groupby('Category')['Installs'].sum().nlargest(10).index
        f5_top = f5[f5['Category'].isin(top10_cats)].groupby('Category').agg({'Rating': 'mean', 'Reviews': 'sum'}).reset_index()

        fig5 = go.Figure(data=[
            go.Bar(name='Average Rating', x=f5_top['Category'], y=f5_top['Rating'], marker_color='#38bdf8', yaxis='y', offsetgroup=1),
            go.Bar(name='Total Reviews', x=f5_top['Category'], y=f5_top['Reviews'], marker_color='#818cf8', yaxis='y2', offsetgroup=2)
        ])
        fig5.update_layout(
            yaxis=dict(title="Average Rating", gridcolor='#374151'),
            yaxis2=dict(title="Total Reviews", overlaying='y', side='right', showgrid=False),
            barmode='group', title="Avg Rating & Reviews Comparison"
        )
        st.plotly_chart(apply_aesthetic_theme(fig5), use_container_width=True)
    else:
        show_time_restriction_msg("Grouped Bar Chart", "3 PM", "5 PM")

# 6. DUAL-AXIS CHART
with tab6:
    st.subheader("6. Dual-Axis Chart: Installs vs Revenue")
    if is_time_between(13, 14):
        f6 = df[
            (df['Installs'] >= 10000) &
            (df['Revenue'] >= 10000) &
            (df['Android_Numeric'] > 4.0) &
            (df['Size'] > 15) &
            (df['Content Rating'] == 'Everyone') &
            (df['App'].str.len() <= 30)
        ].copy()

        top3_cats = f6.groupby('Category')['Installs'].sum().nlargest(3).index
        f6_top = f6[f6['Category'].isin(top3_cats)].groupby(['Category', 'Type']).agg({'Installs': 'mean', 'Revenue': 'sum'}).reset_index()

        fig6 = go.Figure()
        fig6.add_trace(go.Bar(x=f6_top['Category'] + " (" + f6_top['Type'] + ")", y=f6_top['Installs'], name="Avg Installs", marker_color='#34d399', yaxis="y"))
        fig6.add_trace(go.Scatter(x=f6_top['Category'] + " (" + f6_top['Type'] + ")", y=f6_top['Revenue'], name="Total Revenue ($)", line=dict(color='#fbbf24', width=3), yaxis="y2", mode='lines+markers'))

        fig6.update_layout(
            title="Avg Installs vs Revenue (Free vs Paid)",
            yaxis=dict(title="Avg Installs", gridcolor='#374151'),
            yaxis2=dict(title="Total Revenue ($)", overlaying="y", side="right", showgrid=False)
        )
        st.plotly_chart(apply_aesthetic_theme(fig6), use_container_width=True)
    else:
        show_time_restriction_msg("Dual-Axis Chart", "1 PM", "2 PM")