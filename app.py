import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime
import pytz

# Set page configuration
st.set_page_config(
    page_title="App Store Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Function to generate sample Google Play Store dataset
@st.cache_data
def load_sample_data():
    np.random.seed(42)
    categories = ['Game', 'Beauty', 'Business', 'Comics', 'Communication', 'Dating', 'Entertainment', 'Social', 'Event', 'Tools', 'Productivity', 'Medical']
    
    apps_data = []
    # Game apps
    game_names = ['PixelQuest', 'DragonRealm', 'CyberRunner', 'BattleZone', 'ShadowKnight', 'NinjaStrike', 'HeroLegend']
    for name in game_names:
        apps_data.append({'App': name, 'Category': 'Game', 'Rating': round(np.random.uniform(3.6, 4.9), 1), 'Reviews': np.random.randint(600, 500000), 'Size_MB': round(np.random.uniform(15, 120), 1), 'Installs': np.random.randint(55000, 5000000), 'Sentiment_Subjectivity': round(np.random.uniform(0.51, 0.95), 2)})
    
    # Beauty apps
    beauty_names = ['GlowUp', 'GlamourBeauty', 'MakeOverPro', 'SkinCareDaily', 'BeautyCam']
    for name in beauty_names:
        apps_data.append({'App': name, 'Category': 'Beauty', 'Rating': round(np.random.uniform(3.7, 4.8), 1), 'Reviews': np.random.randint(600, 80000), 'Size_MB': round(np.random.uniform(10, 50), 1), 'Installs': np.random.randint(60000, 1000000), 'Sentiment_Subjectivity': round(np.random.uniform(0.52, 0.90), 2)})
        
    # Business apps
    biz_names = ['WorkFlow', 'BizTracker', 'CorpMail', 'TradePro', 'MarketPoint']
    for name in biz_names:
        apps_data.append({'App': name, 'Category': 'Business', 'Rating': round(np.random.uniform(3.6, 4.7), 1), 'Reviews': np.random.randint(700, 150000), 'Size_MB': round(np.random.uniform(8, 60), 1), 'Installs': np.random.randint(52000, 2000000), 'Sentiment_Subjectivity': round(np.random.uniform(0.51, 0.85), 2)})

    # Comics apps
    comic_names = ['ComicWorld', 'MangaReader', 'ToonZone', 'GraphicNovelHub']
    for name in comic_names:
        apps_data.append({'App': name, 'Category': 'Comics', 'Rating': round(np.random.uniform(3.8, 4.6), 1), 'Reviews': np.random.randint(550, 40000), 'Size_MB': round(np.random.uniform(12, 45), 1), 'Installs': np.random.randint(51000, 800000), 'Sentiment_Subjectivity': round(np.random.uniform(0.55, 0.88), 2)})

    # Communication apps
    comm_names = ['ChatNow', 'ConnectMe', 'TalkPact', 'VocalLink']
    for name in comm_names:
        apps_data.append({'App': name, 'Category': 'Communication', 'Rating': round(np.random.uniform(3.6, 4.8), 1), 'Reviews': np.random.randint(1000, 1000000), 'Size_MB': round(np.random.uniform(15, 80), 1), 'Installs': np.random.randint(100000, 10000000), 'Sentiment_Subjectivity': round(np.random.uniform(0.51, 0.80), 2)})

    # Dating apps
    dating_names = ['LoveMatch', 'PairUp', 'HeartSync', 'DateMeNow']
    for name in dating_names:
        apps_data.append({'App': name, 'Category': 'Dating', 'Rating': round(np.random.uniform(3.6, 4.5), 1), 'Reviews': np.random.randint(800, 200000), 'Size_MB': round(np.random.uniform(18, 55), 1), 'Installs': np.random.randint(60000, 3000000), 'Sentiment_Subjectivity': round(np.random.uniform(0.53, 0.92), 2)})

    # Entertainment apps
    ent_names = ['FlickPlay', 'MediaZone', 'BingeWatch', 'FunCinema']
    for name in ent_names:
        apps_data.append({'App': name, 'Category': 'Entertainment', 'Rating': round(np.random.uniform(3.7, 4.9), 1), 'Reviews': np.random.randint(1200, 500000), 'Size_MB': round(np.random.uniform(20, 95), 1), 'Installs': np.random.randint(70000, 5000000), 'Sentiment_Subjectivity': round(np.random.uniform(0.51, 0.89), 2)})

    # Social apps
    social_names = ['NetCircle', 'FriendHub', 'PeopleConnect', 'VibeZone']
    for name in social_names:
        apps_data.append({'App': name, 'Category': 'Social', 'Rating': round(np.random.uniform(3.6, 4.7), 1), 'Reviews': np.random.randint(900, 800000), 'Size_MB': round(np.random.uniform(14, 70), 1), 'Installs': np.random.randint(80000, 8000000), 'Sentiment_Subjectivity': round(np.random.uniform(0.52, 0.86), 2)})

    # Event apps
    event_names = ['EventPlan', 'PartyGuide', 'MeetPoint', 'GatherUp']
    for name in event_names:
        apps_data.append({'App': name, 'Category': 'Event', 'Rating': round(np.random.uniform(3.7, 4.6), 1), 'Reviews': np.random.randint(520, 30000), 'Size_MB': round(np.random.uniform(8, 35), 1), 'Installs': np.random.randint(53000, 500000), 'Sentiment_Subjectivity': round(np.random.uniform(0.54, 0.91), 2)})

    # Add extra apps that should be filtered out (e.g. contain 'S', low rating, low reviews, low installs, low subjectivity)
    apps_data.extend([
        {'App': 'SuperGame', 'Category': 'Game', 'Rating': 4.5, 'Reviews': 10000, 'Size_MB': 50, 'Installs': 100000, 'Sentiment_Subjectivity': 0.7}, # contains 'S'
        {'App': 'StarApp', 'Category': 'Beauty', 'Rating': 4.2, 'Reviews': 8000, 'Size_MB': 25, 'Installs': 80000, 'Sentiment_Subjectivity': 0.6},   # contains 'S'
        {'App': 'BadGame', 'Category': 'Game', 'Rating': 2.8, 'Reviews': 2000, 'Size_MB': 40, 'Installs': 100000, 'Sentiment_Subjectivity': 0.7},   # Rating <= 3.5
        {'App': 'TinyApp', 'Category': 'Business', 'Rating': 4.1, 'Reviews': 100, 'Size_MB': 15, 'Installs': 80000, 'Sentiment_Subjectivity': 0.7},  # Reviews <= 500
        {'App': 'LowInstall', 'Category': 'Comics', 'Rating': 4.0, 'Reviews': 1000, 'Size_MB': 20, 'Installs': 10000, 'Sentiment_Subjectivity': 0.7},# Installs <= 50k
        {'App': 'LowSubjective', 'Category': 'Social', 'Rating': 4.3, 'Reviews': 1500, 'Size_MB': 30, 'Installs': 90000, 'Sentiment_Subjectivity': 0.3} # Subjectivity <= 0.5
    ])
    
    return pd.DataFrame(apps_data)

# App UI
st.title("📱 App Analytics Dashboard")
st.markdown("### Real-time Market Intelligence & Performance Metrics")

# Current IST Time Check
ist = pytz.timezone('Asia/Kolkata')
current_time_ist = datetime.now(ist)

# Time restriction: 5 PM IST (17:00) to 7 PM IST (19:00)
start_time_hour = 17
end_time_hour = 19

is_active_window = start_time_hour <= current_time_ist.hour < end_time_hour

st.sidebar.header("⏰ Dashboard Control")
st.sidebar.write(f"**Current IST Time:** {current_time_ist.strftime('%I:%M:%S %p IST')}")
st.sidebar.write(f"**Active Window:** 05:00 PM - 07:00 PM IST")

# Option to override time check for testing purposes
override_time = st.sidebar.checkbox("Override Time Restriction (For Testing)", value=False)

if is_active_window or override_time:
    if override_time and not is_active_window:
        st.warning("⚠️ Time restriction overridden for demonstration/testing.")
    else:
        st.success("🟢 Active Window: Dashboard graph is live!")

    df = load_sample_data()

    # --- FILTER IMPLEMENTATION ---
    # 1. Rating > 3.5
    f1 = df['Rating'] > 3.5

    # 2. Categories: Game, Beauty, Business, Comics, Communication, Dating, Entertainment, Social, Event
    target_categories = ['Game', 'Beauty', 'Business', 'Comics', 'Communication', 'Dating', 'Entertainment', 'Social', 'Event']
    f2 = df['Category'].str.title().isin(target_categories)

    # 3. Reviews > 500
    f3 = df['Reviews'] > 500

    # 4. App Name should NOT contain letter "S" or "s"
    f4 = ~df['App'].str.contains('S|s', case=False, na=False)

    # 5. Sentiment Subjectivity > 0.5
    f5 = df['Sentiment_Subjectivity'] > 0.5

    # 6. Installs > 50,000 (50k)
    f6 = df['Installs'] > 50000

    # Combined Filtered DataFrame
    filtered_df = df[f1 & f2 & f3 & f4 & f5 & f6].copy()

    # --- CATEGORY TRANSLATIONS ---
    # Beauty -> Hindi: सौंदर्य
    # Business -> Tamil: வணிகம்
    # Dating -> German: Partnersuche
    category_translation_map = {
        'Beauty': 'सौंदर्य (Beauty)',
        'Business': 'வணிகம் (Business)',
        'Dating': 'Partnersuche (Dating)',
        'Game': 'Game',
        'Comics': 'Comics',
        'Communication': 'Communication',
        'Entertainment': 'Entertainment',
        'Social': 'Social',
        'Event': 'Event'
    }

    filtered_df['Translated_Category'] = filtered_df['Category'].map(category_translation_map)

    # --- COLOR MAP ---
    # Highlight Game category in Pink color (#FF69B4 or pink)
    # Distinct pastel/vibrant palette for other categories
    color_discrete_map = {
        'Game': '#FF1493',  # Deep Pink / Pink
        'सौंदर्य (Beauty)': '#FFB6C1',
        'வணிகம் (Business)': '#4682B4',
        'Partnersuche (Dating)': '#BA55D3',
        'Comics': '#FFA500',
        'Communication': '#20B2AA',
        'Entertainment': '#9370DB',
        'Social': '#3CB371',
        'Event': '#FF6347'
    }

    st.markdown("#### App Size vs Average Rating (Bubble Size = Installs)")

    # Plotly Bubble Chart
    fig = px.scatter(
        filtered_df,
        x='Size_MB',
        y='Rating',
        size='Installs',
        color='Translated_Category',
        color_discrete_map=color_discrete_map,
        hover_name='App',
        hover_data={
            'Category': True,
            'Translated_Category': False,
            'Rating': ':.1f',
            'Size_MB': ':.1f MB',
            'Installs': ':,',
            'Reviews': ':,',
            'Sentiment_Subjectivity': ':.2f'
        },
        labels={
            'Size_MB': 'App Size (MB)',
            'Rating': 'Average Rating',
            'Translated_Category': 'App Category',
            'Installs': 'Number of Installs'
        },
        size_max=45,
        height=600
    )

    fig.update_layout(
        template='plotly_dark',
        title=dict(
            text="<b>App Size vs Rating Analysis</b> (Game Category Highlighted in Pink)",
            x=0.01,
            font=dict(size=18)
        ),
        xaxis=dict(title="App Size (MB)", gridcolor='#333333'),
        yaxis=dict(title="Average Rating (3.5 - 5.0)", range=[3.4, 5.05], gridcolor='#333333'),
        legend=dict(
            title="<b>Category Legend</b>",
            bgcolor="rgba(0,0,0,0.5)",
            bordercolor="gray",
            borderwidth=1
        ),
        margin=dict(l=40, r=40, t=60, b=40)
    )

    st.plotly_chart(fig, use_container_width=True)

    # Data Summary Table
    with st.expander("📊 View Filtered Dataset Table"):
        st.dataframe(
            filtered_df[['App', 'Category', 'Translated_Category', 'Rating', 'Size_MB', 'Installs', 'Reviews', 'Sentiment_Subjectivity']],
            use_container_width=True
        )

else:
    st.error("🔒 **Dashboard Graph Unavailable**")
    st.info(
        f"""
        This visualization is configured to run **strictly between 5:00 PM IST and 7:00 PM IST**.
        
        * **Current Time (IST):** {current_time_ist.strftime('%I:%M:%S %p IST')}
        * **Next Active Window:** 05:00 PM IST
        
        *Note: You can check the 'Override Time Restriction' box in the sidebar to preview the dashboard outside active hours.*
        """
    )
