import streamlit as st

# Set config halaman global di awal
st.set_page_config(
    page_title="Sistem Deteksi Gizi MBG",
    page_icon="🍱",
    layout="wide"
)

# Mendefinisikan halaman
dashboard_page = st.Page(
    "pages/dashboard.py", 
    title="Dashboard Pengenalan", 
    icon="🏠", 
    default=True # Menjadikan halaman Dahsboard sebagai halaman utama
)

deteksi_page = st.Page(
    "pages/deteksi.py", 
    title="Deteksi Gizi", 
    icon="🔍"
)

# Inisialisasi Navigasi Sidebar
pg = st.navigation({
    "Menu Utama": [dashboard_page],
    "Fitur AI": [deteksi_page]
})

# Menjalankan halaman yang sedang dipilih pengguna
pg.run()