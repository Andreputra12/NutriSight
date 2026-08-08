import streamlit as st
import pandas as pd
from ultralytics import YOLO

@st.cache_resource
def load_model():
    return YOLO("model/best.pt")

@st.cache_data
def load_data():
    gizi         = pd.read_excel("data/gizi_mbg.xlsx", sheet_name="Gizi")
    porsi        = pd.read_excel("data/gizi_mbg.xlsx", sheet_name="Porsi")
    akg          = pd.read_excel("data/gizi_mbg.xlsx", sheet_name="AKG")
    rekomendasi_df = pd.read_excel("data/gizi_mbg.xlsx", sheet_name="Rekomendasi")
    
    # Transformasi dataframe rekomendasi menjadi bentuk dictionary dict
    rekomendasi_dict = {}
    for zat in rekomendasi_df['Zat Gizi'].unique():
        df_zat = rekomendasi_df[rekomendasi_df['Zat Gizi'] == zat]
        
        rekomendasi_dict[zat] = {
            "makanan": df_zat[df_zat['Jenis'] == 'makanan']['Menu'].tolist(),
            "minuman": df_zat[df_zat['Jenis'] == 'minuman']['Menu'].tolist()
        }
        
    return gizi, porsi, akg, rekomendasi_dict