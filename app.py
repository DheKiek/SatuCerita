import streamlit as st
import edge_tts
import asyncio
import io
import re

st.set_page_config(page_title="📖 Satu Cerita", page_icon="🎬")
st.title("📖 Satu Cerita")
st.divider()

# ✅ Karya oleh
st.subheader("✍️ Karya")
nama_pembuat = st.text_input("Nama pembuat cerita")

# 📜 Naskah dengan penanda karakter
st.subheader("📜 Naskah Cerita")
st.info("💡 Format: Tulis nama karakter di baris baru tanpa kurung siku, lalu teks ceritanya di bawahnya")
st.code("""BIMA
Ibu, lihat apa yang kutemukan di hutan tadi pagi.

IBU
Apa itu, Nak? Sepertinya ada yang terluka...""", language=None)

cerita_penuh = st.text_area("Tulis naskah lengkap di sini:", height=250,
    value="""BIMA
Ibu, lihat apa yang kutemukan di hutan tadi pagi.

IBU
Apa itu, Nak? Sepertinya ada yang terluka...

BIMA
Iya, Bu. Ini seekor burung kecil, sayapnya terjepit ranting dan berdarah. Aku tidak tega meninggalkannya sendirian di hutan.

IBU
Kamu anak yang baik, Bima. Mari kita obati lukanya perlahan.

BIMA
Nanti kalau sudah sembuh, bolehkah ia tinggal bersama kita?

IBU
Burung itu milik alam, Nak. Kalau ia sudah kuat terbang lagi, biarkan ia bebas kembali ke langit.

BIMA
Baiklah, Bu. Aku akan merawatnya sampai ia siap terbang kembali ke rumahnya.""")

# 🎙️ Atur suara per karakter
st.subheader("🎙️ Atur Suara Karakter")
col1, col2 = st.columns(2)
with col1:
    suara_bima = st.selectbox("Suara Bima", 
        ["id-ID-ArdiNeural 🧑 Pria", "id-ID-GadisNeural 👩 Wanita"])
with col2:
    suara_ibu = st.selectbox("Suara Ibu", 
        ["id-ID-GadisNeural 👩 Wanita", "id-ID-ArdiNeural 🧑 Pria"])

peta_suara = {
    "BIMA": suara_bima.split()[0],
    "IBU": suara_ibu.split()[0]
}

async def buat_suara(teks, suara_tts):
    communicate = edge_tts.Communicate(teks, suara_tts)
    audio_data = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_data += chunk["data"]
    return audio_data

def pisahkan_naskah(teks):
    baris = [b.strip() for b in teks.strip().split("\n") if b.strip()]
    hasil = []
    i = 0
    while i < len(baris):
        nama = baris[i]
        if i + 1 < len(baris):
            teks_bagian = baris[i+1]
            hasil.append((nama, teks_bagian))
        i += 2
    return hasil

if st.button("🎙️ Buat Semua Suara", type="primary") and cerita_penuh.strip():
    bagian_naskah = pisahkan_naskah(cerita_penuh)
    
    if not bagian_naskah:
        st.warning("⚠️ Format naskah salah. Gunakan format: nama karakter di baris baru, lalu teks cerita di bawahnya.")
    else:
        st.success(f"✅ Ditemukan {len(bagian_naskah)} bagian cerita")
        if nama_pembuat:
            st.info(f"✍️ Cerita oleh: **{nama_pembuat}**")
        
        for idx, (nama, teks) in enumerate(bagian_naskah, 1):
            st.markdown("---")
            suara_tts = peta_suara.get(nama, "id-ID-ArdiNeural")
            nama_suara = "Ardi 🧑" if "Ardi" in suara_tts else "Gadis 👩"
            
            with st.spinner(f"Membuat suara {nama}..."):
                audio_data = asyncio.run(buat_suara(teks, suara_tts))
            
            st.markdown(f"**{idx}. {nama}** — ({nama_suara})")
            st.write(teks)  # Hanya teks cerita yang tampil dan terbaca
            st.audio(audio_data, format="audio/mp3")
            
            nama_file = f"{idx}_{nama.lower()}_suara.mp3"
            st.download_button(f"📥 Unduh {nama}", io.BytesIO(audio_data), 
                file_name=nama_file, mime="audio/mpeg", key=f"btn_{idx}")
        
        st.markdown("---")
        st.success("🎉 Semua suara selesai dibuat!")
        st.info("💡 Gabungkan semua file MP3 di CapCut sesuai urutan cerita")

st.divider()
st.caption("💡 Cerita: Bima dan Burung Kecil")
