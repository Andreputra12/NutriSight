import random

def hitung_gizi(kelas_terdeteksi, gizi_df, porsi_df):
    total = {
        "Kalori"      : 0,
        "Protein"     : 0,
        "Karbohidrat" : 0,
        "Lemak"       : 0
    }
    
    detail = []
    
    for kelas in kelas_terdeteksi:
        gizi_row  = gizi_df[gizi_df['Class'] == kelas]
        porsi_row = porsi_df[porsi_df['Class'] == kelas]
        
        if gizi_row.empty or porsi_row.empty:
            continue
        
        porsi_gram = porsi_row['Porsi Standar'].values[0]
        
        if isinstance(porsi_gram, str):
            porsi_gram = float(porsi_gram.replace(' gram', ''))
        
        faktor = porsi_gram / 100
        
        kalori = round(gizi_row['Kalori (kkal)'].values[0] * faktor, 1)
        prot   = round(gizi_row['Protein (g)'].values[0]   * faktor, 1)
        karbo  = round(gizi_row['Karbo (g)'].values[0]     * faktor, 1)
        lemak  = round(gizi_row['Lemak (g)'].values[0]     * faktor, 1)
        
        total["Kalori"]      += kalori
        total["Protein"]     += prot
        total["Karbohidrat"] += karbo
        total["Lemak"]       += lemak
        
        detail.append({
            "Makanan"     : kelas,
            "Porsi"       : f"{int(porsi_gram)}g",
            "Kalori"      : f"{kalori} kkal",
            "Protein"     : f"{prot} g",
            "Karbohidrat" : f"{karbo} g",
            "Lemak"       : f"{lemak} g"
        })
    
    return total, detail


def nilai_gizi(total, akg_df, jenis_kelamin):
    akg_row = akg_df[akg_df['Jenis Kelamin'] == jenis_kelamin]
    
    akg = {}
    for _, row in akg_row.iterrows():
        akg[row['Zat Gizi']] = row['30% Makan Siang']
    
    persen = {
        "Kalori"      : round((total["Kalori"]      / akg.get("Kalori", 1))      * 100, 1),
        "Protein"     : round((total["Protein"]     / akg.get("Protein", 1))     * 100, 1),
        "Karbohidrat" : round((total["Karbohidrat"] / akg.get("Karbohidrat", 1)) * 100, 1),
        "Lemak"       : round((total["Lemak"]       / akg.get("Lemak", 1))       * 100, 1)
    }
    
    terpenuhi = sum(1 for p in persen.values() if p >= 80)
    
    if terpenuhi == 4:
        status = "✅ BERGIZI"
        warna  = "success"
    elif terpenuhi >= 2:
        status = "⚠️ KURANG BERGIZI"
        warna  = "warning"
    else:
        status = "❌ TIDAK BERGIZI"
        warna  = "error"
    
    return persen, status, warna, akg


def buat_rekomendasi(persen, status, database_rekomendasi):
    rekomendasi = []
    
    if status == "✅ BERGIZI":
        return None
    
    kurang = {
        zat: pct 
        for zat, pct in persen.items() 
        if pct < 80
    }
    
    for zat, pct in kurang.items():
        if zat in database_rekomendasi:
            makanan = random.sample(
                database_rekomendasi[zat]["makanan"],
                min(2, len(database_rekomendasi[zat]["makanan"]))
            )
            minuman = random.sample(
                database_rekomendasi[zat]["minuman"],
                min(1, len(database_rekomendasi[zat]["minuman"]))
            )
            
            rekomendasi.append({
                "zat"    : zat,
                "persen" : pct,
                "makanan": makanan,
                "minuman": minuman
            })
    
    return rekomendasi