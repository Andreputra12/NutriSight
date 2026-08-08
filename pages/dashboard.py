import streamlit as st
from style import apply_custom_style

def show_dashboard():
    # Memberikan Styling Halaman Dashboard
    apply_custom_style()

    st.title("🍱 Sistem Deteksi Gizi Makan Bergizi Gratis (MBG)")
    st.subheader("Mewujudkan Generasi Emas yang Sehat dan Cerdas")
    st.divider()

    st.markdown("""
    ### 📌 Tentang Aplikasi
    Aplikasi **Sistem Deteksi Gizi MBG** adalah platform cerdas berbasis Artificial Intelligence (AI) yang dirancang untuk mendukung transparansi dan standardisasi kualitas nutrisi pada program **Makan Bergizi Gratis (MBG)**. 
    
    Dengan memanfaatkan model visi komputer (*Object Detection*), sistem ini mampu mengenali jenis hidangan di atas nampan secara otomatis dan mengalkulasi pemenuhan **Angka Kecukupan Gizi (AKG)** secara *real-time*.
    """)

    st.divider()

    # Fitur-Fitur Utama
    st.markdown("### 🚀 Fitur Utama Aplikasi")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        #### 🔍 Deteksi Otomatis
        Cukup unggah foto nampan makanan, AI (YOLO) akan mendeteksi komponen makanan seperti nasi, lauk-pauk, sayur, hingga buah dalam hitungan detik.
        """)
        
    with col2:
        st.markdown("""
        #### 🧮 Analisis AKG Akurat
        Menghitung total Kalori, Protein, Karbohidrat, dan Lemak berdasarkan porsi standar Permenkes No. 28 Tahun 2019 khusus usia sekolah (16-18 tahun).
        """)
        
    with col3:
        st.markdown("""
        #### 💡 Rekomendasi Cerdas
        Jika menu yang disajikan dinilai kurang memenuhi standar (di bawah 80% AKG makan siang), sistem akan memberikan alternatif makanan/minuman tambahan.
        """)

    st.divider()

    # Panduan Penggunaan
    st.markdown("""
    ### 📖 Cara Menggunakan Aplikasi
    1. Pilih halaman **🔍 Deteksi Gizi** pada sidebar di sebelah kiri.
    2. Atur **Jenis Kelamin** target penerima manfaat pada menu pengaturan sidebar.
    3. Unggah foto nampan makanan MBG dengan pencahayaan yang cukup dan posisi tegak lurus (Top-Down view).
    4. Selesai! Sistem akan menampilkan hasil deteksi beserta analisis kelayakan gizinya.
    """)

    st.info("💡 *Aplikasi ini menggunakan standar pemenuhan 30% kebutuhan gizi makan siang dari total AKG Harian.*")

# Jalankan fungsi utama halaman
if __name__ == "__main__":
    show_dashboard()