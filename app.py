import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import pytz

# Page Setup & Dark Theme CSS Injection
st.set_page_config(page_title="Google Play App Analytics Dashboard", layout="wide")

# Custom Dark CSS Styling
st.markdown("""
    <style>
    /* Dark Background for Main Body & Sidebar */
    .stApp {
        background-color: #0E1117;
        color: #E0E0E0;
    }
    section[data-testid="stSidebar"] {
        background-color: #161B22;
    }
    /* Tab Styling */
    button[data-baseweb="tab"] {
        color: #8B949E !important;
        font-weight: 600;
    }
    button[aria-selected="true"] {
        color: #58A6FF !important;
        border-bottom-color: #58A6FF !important;
    }
    /* Header Styling */
    h1, h2, h3 {
        color: #F0F6FC !important;
    }
    </style>
""", unsafe_allow_html=True)

st.title("📱 Google Play App Analytics Dashboard")

# IST Time Check Utility
ist = pytz.timezone('Asia/Kolkata')
now = datetime.now(ist)
current_hour = now.hour
st.sidebar.info(f"⏰ **Current IST Time:** {now.strftime('%I:%M:%S %p IST')}")

def is_time_between(start_hour, end_hour):
    return start_hour <= current_hour < end_hour

def show_time_restriction_msg(chart_name, start_time, end_time):
    st.warning(f"🔒 **{chart_name}** is restricted right now. It is displayed only between **{start_time}** and **{end_time}**.")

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

# Tabs for 6 Visualizations
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "1. Bubble Chart", 
    "2. Choropleth Map", 
    "3. Time Series Line", 
    "4. Stacked Area", 
    "5. Grouped Bar", 
    "6. Dual-Axis"
])

# -------------------------------------------------------------
# 1. BUBBLE CHART (5 PM to 7 PM IST -> 17 to 19)
# -------------------------------------------------------------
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

        color_map = {cat: '#FF69B4' if 'Game' in cat else px.colors.qualitative.Plotly[i%10] for i, cat in enumerate(f1['Category_Display'].unique())}

        fig1 = px.scatter(
            f1, x='Size', y='Rating', size='Installs', color='Category_Display',
            hover_name='App', title="App Size vs Rating (Game Highlighted in Pink)",
            color_discrete_map=color_map, size_max=60,
            template="plotly_dark"
        )
        st.plotly_chart(fig1, use_container_width=True)
    else:
        show_time_restriction_msg("Bubble Chart", "5 PM IST", "7 PM IST")

# -------------------------------------------------------------
# 2. INTERACTIVE CHOROPLETH MAP (6 PM to 8 PM IST -> 18 to 20)
# -------------------------------------------------------------
with tab2:
    st.subheader("2. Interactive Choropleth Map: Global Installs by Category")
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
            hover_name="Category", color_continuous_scale="Viridis",
            title="Global Installs (Top 5 Categories, Excluded A/C/G/S)",
            template="plotly_dark"
        )
        st.plotly_chart(fig2, use_container_width=True)
    else:
        show_time_restriction_msg("Choropleth Map", "6 PM IST", "8 PM IST")

# -------------------------------------------------------------
# 3. TIME SERIES LINE CHART (6 PM to 9 PM IST -> 18 to 21)
# -------------------------------------------------------------
with tab3:
    st.subheader("3. Time Series Line Chart: Total Installs Trend")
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

        fig3 = px.line(df_ts, x='Date', y='Installs', color='Category', title="Monthly Total Installs Trend", template="plotly_dark")
        st.plotly_chart(fig3, use_container_width=True)
    else:
        show_time_restriction_msg("Time Series Line Chart", "6 PM IST", "9 PM IST")

# -------------------------------------------------------------
# 4. STACKED AREA CHART (4 PM to 6 PM IST -> 16 to 18)
# -------------------------------------------------------------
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

        fig4 = px.area(df_area, x='Date', y='Installs', color='Category', title="Cumulative Installs over Time", template="plotly_dark")
        st.plotly_chart(fig4, use_container_width=True)
    else:
        show_time_restriction_msg("Stacked Area Chart", "4 PM IST", "6 PM IST")

# -------------------------------------------------------------
# 5. GROUPED BAR CHART (3 PM to 5 PM IST -> 15 to 17)
# -------------------------------------------------------------
with tab5:
    st.subheader("5. Grouped Bar Chart: Rating vs Review Count")
    if is_time_between(15, 17):
        f5 = df[
            (df['Rating'] >= 4.0) &
            (df['Size'] >= 10) &
            (df['Last Updated'].dt.month == 1)
        ].copy()

        top10_cats = f5.groupby('Category')['Installs'].sum().nlargest(10).index
        f5_top = f5[f5['Category'].isin(top10_cats)].groupby('Category').agg({'Rating': 'mean', 'Reviews': 'sum'}).reset_index()

        fig5 = go.Figure(data=[
            go.Bar(name='Average Rating', x=f5_top['Category'], y=f5_top['Rating'], yaxis='y', offsetgroup=1),
            go.Bar(name='Total Reviews', x=f5_top['Category'], y=f5_top['Reviews'], yaxis='y2', offsetgroup=2)
        ])
        fig5.update_layout(
            yaxis=dict(title="Average Rating"),
            yaxis2=dict(title="Total Reviews", overlaying='y', side='right'),
            barmode='group', title="Avg Rating & Total Reviews (Top 10 Categories)",
            template="plotly_dark"
        )
        st.plotly_chart(fig5, use_container_width=True)
    else:
        show_time_restriction_msg("Grouped Bar Chart", "3 PM IST", "5 PM IST")

# -------------------------------------------------------------
# 6. DUAL-AXIS CHART (1 PM to 2 PM IST -> 13 to 14)
# -------------------------------------------------------------
with tab6:
    st.subheader("6. Dual-Axis Chart: Installs vs Revenue (Free vs Paid)")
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
        fig6.add_trace(go.Bar(x=f6_top['Category'] + " (" + f6_top['Type'] + ")", y=f6_top['Installs'], name="Avg Installs", yaxis="y"))
        fig6.add_trace(go.Scatter(x=f6_top['Category'] + " (" + f6_top['Type'] + ")", y=f6_top['Revenue'], name="Total Revenue ($)", yaxis="y2", mode='lines+markers'))

        fig6.update_layout(
            title="Avg Installs vs Revenue (Free vs Paid in Top 3 Categories)",
            yaxis=dict(title="Avg Installs"),
            yaxis2=dict(title="Total Revenue ($)", overlaying="y", side="right"),
            template="plotly_dark"
        )
        st.plotly_chart(fig6, use_container_width=True)
    else:
        show_time_restriction_msg("Dual-Axis Chart", "1 PM IST", "2 PM IST")