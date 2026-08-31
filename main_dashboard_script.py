import pandas as pd
import numpy as np
import plotly.express as px
from datetime import datetime
import pytz

def generate_dashboard():
    # 1. IST Time Check (5 PM to 7 PM IST)
    ist = pytz.timezone('Asia/Kolkata')
    now = datetime.now(ist)
    
    print(f"Current IST Time: {now.strftime('%I:%M:%S %p IST')}")
    
    is_active = 17 <= now.hour < 19
    
    if not is_active:
        print("Outside 5 PM - 7 PM IST window. Graph display restricted.")
        # Create restriction HTML
        html_content = f"""
        <html>
        <head><title>Dashboard Unavailable</title></head>
        <body style="font-family:Arial, sans-serif; background-color:#121212; color:#ffffff; text-align:center; padding:100px;">
            <div style="border:1px solid #333; padding:40px; border-radius:10px; display:inline-block; background-color:#1e1e1e;">
                <h1 style="color:#ff4d4d;">🔒 Dashboard Unavailable</h1>
                <p style="font-size:18px;">This graph is configured to work strictly between <b>5:00 PM IST</b> and <b>7:00 PM IST</b>.</p>
                <p style="color:#aaa;">Current Time: {now.strftime('%I:%M:%S %p IST')}</p>
            </div>
        </body>
        </html>
        """
        with open("app_dashboard.html", "w", encoding="utf-8") as f:
            f.write(html_content)
        return

    # Generate synthetic dataset
    np.random.seed(42)
    apps_data = [
        {'App': 'PixelQuest', 'Category': 'Game', 'Rating': 4.8, 'Reviews': 450000, 'Size_MB': 85.5, 'Installs': 4500000, 'Sentiment_Subjectivity': 0.82},
        {'App': 'DragonRealm', 'Category': 'Game', 'Rating': 4.6, 'Reviews': 320000, 'Size_MB': 110.0, 'Installs': 3100000, 'Sentiment_Subjectivity': 0.78},
        {'App': 'CyberRunner', 'Category': 'Game', 'Rating': 4.4, 'Reviews': 180000, 'Size_MB': 95.2, 'Installs': 2200000, 'Sentiment_Subjectivity': 0.75},
        {'App': 'GlowUp', 'Category': 'Beauty', 'Rating': 4.5, 'Reviews': 75000, 'Size_MB': 35.0, 'Installs': 850000, 'Sentiment_Subjectivity': 0.88},
        {'App': 'GlamourBeauty', 'Category': 'Beauty', 'Rating': 4.3, 'Reviews': 52000, 'Size_MB': 28.4, 'Installs': 600000, 'Sentiment_Subjectivity': 0.81},
        {'App': 'WorkFlow', 'Category': 'Business', 'Rating': 4.2, 'Reviews': 110000, 'Size_MB': 42.0, 'Installs': 1500000, 'Sentiment_Subjectivity': 0.65},
        {'App': 'BizTracker', 'Category': 'Business', 'Rating': 4.1, 'Reviews': 64000, 'Size_MB': 22.5, 'Installs': 900000, 'Sentiment_Subjectivity': 0.61},
        {'App': 'ComicWorld', 'Category': 'Comics', 'Rating': 4.6, 'Reviews': 38000, 'Size_MB': 38.0, 'Installs': 720000, 'Sentiment_Subjectivity': 0.84},
        {'App': 'ChatNow', 'Category': 'Communication', 'Rating': 4.7, 'Reviews': 950000, 'Size_MB': 65.0, 'Installs': 8500000, 'Sentiment_Subjectivity': 0.72},
        {'App': 'LoveMatch', 'Category': 'Dating', 'Rating': 4.3, 'Reviews': 180000, 'Size_MB': 48.0, 'Installs': 2500000, 'Sentiment_Subjectivity': 0.89},
        {'App': 'PairUp', 'Category': 'Dating', 'Rating': 4.1, 'Reviews': 92000, 'Size_MB': 36.5, 'Installs': 1200000, 'Sentiment_Subjectivity': 0.83},
        {'App': 'FlickPlay', 'Category': 'Entertainment', 'Rating': 4.8, 'Reviews': 490000, 'Size_MB': 88.0, 'Installs': 4800000, 'Sentiment_Subjectivity': 0.79},
        {'App': 'NetCircle', 'Category': 'Social', 'Rating': 4.4, 'Reviews': 780000, 'Size_MB': 58.0, 'Installs': 7500000, 'Sentiment_Subjectivity': 0.74},
        {'App': 'EventPlan', 'Category': 'Event', 'Rating': 4.2, 'Reviews': 28000, 'Size_MB': 18.5, 'Installs': 420000, 'Sentiment_Subjectivity': 0.80},
        # Excluded entries
        {'App': 'SuperGame', 'Category': 'Game', 'Rating': 4.7, 'Reviews': 100000, 'Size_MB': 50.0, 'Installs': 1000000, 'Sentiment_Subjectivity': 0.70}, # 'S' letter
        {'App': 'StarBeauty', 'Category': 'Beauty', 'Rating': 4.6, 'Reviews': 80000, 'Size_MB': 30.0, 'Installs': 500000, 'Sentiment_Subjectivity': 0.75}, # 'S' letter
        {'App': 'BadRating', 'Category': 'Game', 'Rating': 3.1, 'Reviews': 2000, 'Size_MB': 40.0, 'Installs': 100000, 'Sentiment_Subjectivity': 0.70},  # Rating <= 3.5
    ]
    
    df = pd.DataFrame(apps_data)
    
    # Apply Filtering Rules
    df_filtered = df[
        (df['Rating'] > 3.5) &
        (df['Reviews'] > 500) &
        (~df['App'].str.contains('S|s', case=False, na=False)) &
        (df['Sentiment_Subjectivity'] > 0.5) &
        (df['Installs'] > 50000) &
        (df['Category'].isin(['Game', 'Beauty', 'Business', 'Comics', 'Communication', 'Dating', 'Entertainment', 'Social', 'Event']))
    ].copy()

    # Category translations
    trans_map = {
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
    df_filtered['Category_Translated'] = df_filtered['Category'].map(trans_map)

    # Color map - Game highlighted in Pink
    colors = {
        'Game': '#FF1493',  # Pink
        'सौंदर्य (Beauty)': '#FFB6C1',
        'வணிகம் (Business)': '#4682B4',
        'Partnersuche (Dating)': '#BA55D3',
        'Comics': '#FFA500',
        'Communication': '#20B2AA',
        'Entertainment': '#9370DB',
        'Social': '#3CB371',
        'Event': '#FF6347'
    }

    fig = px.scatter(
        df_filtered,
        x='Size_MB',
        y='Rating',
        size='Installs',
        color='Category_Translated',
        color_discrete_map=colors,
        hover_name='App',
        title='App Size vs Rating Analysis (Bubble Size = Installs)',
        labels={'Size_MB': 'App Size (MB)', 'Rating': 'Average Rating', 'Category_Translated': 'Category'},
        size_max=50
    )
    
    fig.update_layout(template='plotly_dark')
    fig.write_html("app_dashboard.html")
    print("Dashboard saved to app_dashboard.html")

if __name__ == '__main__':
    generate_dashboard()
