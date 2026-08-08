import streamlit as st
import pandas as pd
import cv2
from PIL import Image, ImageOps
import tempfile
import os

from database import load_model, load_data
from nutrition import hitung_gizi, nilai_gizi, buat_rekomendasi

from style import apply_custom_style

def show_deteksi():
    # Memberikan Styling ke Halaman Deteksi
    apply_custom_style()

    # Load resource
    model = load_model()
    gizi_df, porsi_df, akg_df, rekomendasi_dict = load_data()

    # Confidence threshold ditetapkan tetap
    conf_threshold = 0.5

    st.title("🔍 Deteksi Kelayakan Gizi")
    st.subheader("Analisis Kandungan Nutrisi Nampan MBG")
    st.divider()

    # Sidebar khusus halaman deteksi
    with st.sidebar:
        st.header("⚙️ Pengaturan Analisis")
        jenis_kelamin = st.radio(
            "Jenis Kelamin:",
            options=["Laki-laki", "Perempuan"],
            index=0
        )
        st.divider()
        st.info("📋 Standar AKG berdasarkan Permenkes No. 28 Tahun 2019 (Usia 16-18 tahun)")

    # Upload foto
    st.subheader("📸 Upload Foto Nampan MBG")
    uploaded = st.file_uploader(
        "Pilih foto nampan MBG",
        type=None  
    )

    if uploaded is not None:
        # Validasi ekstensi
        ext = uploaded.name.split(".")[-1].lower()
        if ext not in ["jpg", "jpeg", "png"]:
            st.error(f"❌ File **{uploaded.name}** ditolak. Ekstensi `.{ext}` tidak didukung — harap upload file JPG atau PNG.")
            st.stop()

        # Validasi isi file benar-benar gambar valid
        try:
            image = Image.open(uploaded)
            image.verify()
            uploaded.seek(0)
            image = Image.open(uploaded)

            if image.format not in ["JPEG", "PNG"]:
                st.error(f"❌ File **{uploaded.name}** ditolak. Formatnya ({image.format}) bukan JPG/PNG yang valid.")
                st.stop()

        except Exception:
            st.error(f"❌ File **{uploaded.name}** ditolak. File rusak atau bukan gambar yang bisa dibaca.")
            st.stop()

        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📷 Foto Asli")
            st.image(image, width="stretch")
        
        with st.spinner("🔍 Mendeteksi makanan..."):
            with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp:
                image = ImageOps.exif_transpose(image)  
                if image.mode == 'RGBA':
                    image = image.convert('RGB')
                image.save(tmp.name)  
                tmp_path = tmp.name
            
            results = model.predict(source=tmp_path, conf=conf_threshold, imgsz=640, verbose=False)
            result = results[0]
            img_result = cv2.cvtColor(result.plot(), cv2.COLOR_BGR2RGB)
            
            kelas_names = model.names
            kelas_detected = []
            if result.boxes is not None:
                for box in result.boxes:
                    kelas_nama = kelas_names[int(box.cls)]
                    if kelas_nama not in kelas_detected:
                        kelas_detected.append(kelas_nama)
            os.unlink(tmp_path)
        
        with col2:
            st.subheader("🔍 Hasil Deteksi")
            st.image(img_result, width="stretch")
        
        st.divider()
        
        if len(kelas_detected) == 0:
            st.warning("⚠️ Tidak ada makanan yang terdeteksi. Coba turunkan confidence threshold.")
        else:
            st.subheader("🍽️ Makanan Terdeteksi")
            cols = st.columns(len(kelas_detected))
            for i, kelas in enumerate(kelas_detected):
                with cols[i]:
                    st.success(f"✅ {kelas}")
            
            st.divider()
            
            total, detail = hitung_gizi(kelas_detected, gizi_df, porsi_df)
            persen, status, warna, akg = nilai_gizi(total, akg_df, jenis_kelamin)
            
            st.subheader("📊 Hasil Penilaian Gizi")
            if warna == "success": st.success(f"## {status}")
            elif warna == "warning": st.warning(f"## {status}")
            else: st.error(f"## {status}")
            
            st.divider()
            
            # Metrik Gizi
            st.subheader("🧮 Kandungan Gizi")
            col1, col2, col3, col4 = st.columns(4)
            col1.metric(label="🔥 Kalori", value=f"{total['Kalori']} kkal", delta=f"{persen['Kalori']}% AKG")
            col2.metric(label="💪 Protein", value=f"{total['Protein']} g", delta=f"{persen['Protein']}% AKG")
            col3.metric(label="🌾 Karbohidrat", value=f"{total['Karbohidrat']} g", delta=f"{persen['Karbohidrat']}% AKG")
            col4.metric(label="🥑 Lemak", value=f"{total['Lemak']} g", delta=f"{persen['Lemak']}% AKG")
            
            st.divider()
            
            # Progress Bar Pemenuhan AKG
            st.subheader("📈 Persentase Pemenuhan AKG")
            for zat, pct in persen.items():
                col_l, col_r = st.columns([3, 1])
                with col_l:
                    st.progress(min(pct/100, 1.0), text=f"{zat}: {pct}%")
                with col_r:
                    if pct >= 80: st.success("✅ Cukup")
                    elif pct >= 60: st.warning("⚠️ Kurang")
                    else: st.error("❌ Sangat Kurang")
            
            st.divider()
            
            # Detail per Makanan
            st.subheader("📋 Detail Gizi Per Makanan")
            st.dataframe(pd.DataFrame(detail), use_container_width=True)
            
            st.divider()
            st.subheader("📏 Standar AKG Makan Siang")
            st.caption(f"Berdasarkan AKG 2019 untuk {jenis_kelamin} usia 16-18 tahun (30% kebutuhan harian)")
            
            akg_display = {
                "Zat Gizi"        : list(akg.keys()),
                "Standar (30%)"   : [f"{v}" for v in akg.values()],
                "Hasil Deteksi"   : [f"{total['Kalori']} kkal", f"{total['Protein']} g", f"{total['Karbohidrat']} g", f"{total['Lemak']} g"],
                "Status": ["✅ Tercukupi" if persen[z] >= 80 else "⚠️ Kurang Tercukupi" if persen[z] >= 60 else "❌ Tidak Tercukupi" for z in ["Kalori","Protein","Karbohidrat","Lemak"]]
            }
            st.dataframe(pd.DataFrame(akg_display), use_container_width=True)

            # Rekomendasi Tambahan
            st.divider()
            st.subheader("💡 Rekomendasi Pilihan Tambahan Makanan & Minuman")
            if status == "✅ BERGIZI":
                st.success("### 🎉 Menu MBG Sudah Bergizi!\nPertahankan pola makan sehat ini.")
            else:
                rekomen = buat_rekomendasi(persen, status, rekomendasi_dict)
                if rekomen:
                    for r in rekomen:
                        with st.expander(f"⚠️ {r['zat']} baru terpenuhi {r['persen']}% — Klik untuk rekomendasi"):
                            c1, c2 = st.columns(2)
                            c1.markdown("**🍽️ Tambahkan makanan:**")
                            for m in r['makanan']: c1.markdown(f"- {m}")
                            c2.markdown("**🥤 Atau minuman:**")
                            for m in r['minuman']: c2.markdown(f"- {m}")
    else:
        st.info("👆 Upload foto nampan MBG untuk memulai deteksi")

if __name__ == "__main__":
    show_deteksi()