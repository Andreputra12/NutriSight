import streamlit as st

def apply_custom_style():
    custom_css = """
    <style>
        /* 1. Mengubah Font Global & Background Utama */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        
        html, body, [data-testid="stAppViewContainer"] {
            font-family: 'Inter', sans-serif;
            background-color: #f4f6f9 !important; /* Abu-abu terang template */
            color: #2D3748 !important; /* Teks abu-abu gelap kehitaman agar kontras */
        }

        /* 2. Mengubah Sidebar tetap bersih */
        [data-testid="stSidebar"] {
            background-color: #ffffff !important;
            border-right: 1px solid #e2e8f0;
        }

        /* 3. Membuat Efek Box Putih (Card) untuk Komponen */
        /* Bungkus dataframe, metric, upload box, dan expander */
        div[data-testid="stMetric"], 
        div[data-testid="stFileUploadDropzone"],
        div[data-testid="stExpander"],
        .stDataFrame,
        div.stAlert {
            background-color: #ffffff !important;
            padding: 20px !important;
            border-radius: 12px !important;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03) !important;
            border: 1px solid #e2e8f0 !important;
            margin-bottom: 15px !important;
        }

        div[data-testid="stMetric"] {
            text-align: center !important;
        }
        div[data-testid="stMetricLabel"] {
            color: #718096 !important;
            font-weight: 500 !important;
        }
        div[data-testid="stMetricValue"] {
            color: #1A202C !important;
            font-size: 24px !important;
            font-weight: 700 !important;
        }

        /* 4. Mempercantik Judul dan Subjudul */
        h1 {
            color: #1A202C !important;
            font-weight: 700 !important;
        }
        h2, h3, h4 {
            color: #2D3748 !important;
            font-weight: 600 !important;
        }
        
        /* Merapikan garis pembatas divider */
        hr {
            border-top: 1px solid #e2e8f0 !important;
        }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)