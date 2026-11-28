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
st.info("💡 Gunakan penanda nama karakter di baris baru, contoh:")
st.code("""[BIMA]
Halo Bu, aku pulang!

[IBU]
Selamat datang, Nak. Bagaimana harimu?""", language=None)

cerita_penuh = st.text_area("Tulis naskah lengkap di sini:", height=250,
    value="""[BIMA]
Ibu, lihat apa yang kutemukan di hutan!

[IBU]
Apa itu, Nak?

[BIMA]
Seekor burung kecil sayapnya terluka. Aku ingin merawatnya sampai sembuh.

[IBU]
Itu hal yang baik, Bima. Mari kita bantu bersama-sama.""")

# 🎙️ Atur suara per karakter
st.subheader("🎙️ Atur Suara Karakter")
col1, col2 = st.columns(2)
with col1:
    suara_bima = st.selectbox("Suara Bima", ["id-ID-ArdiNeural 🧑 Pria", "id-ID-GadisNeural 👩 Wanita"])
with col2:
    suara_ibu = st.selectbox("Suara Ibu", ["id-ID-GadisNeural 👩 Wanita", "id-ID-ArdiNeural 🧑 Pria"])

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
    bagian = re.split(r'\n\[([A-Z\s]+)\]\n', teks.strip())
    hasil = []
    i = 0
    while i < len(bagian):
        if i == 0 and not bagian[i].strip():
            i += 1
            continue
        if i + 1 < len(bagian):
            nama = bagian[i].strip()
            teks_bagian = bagian[i+1].strip()
            if nama and teks_bagian:
                hasil.append((nama, teks_bagian))
        i += 2
    return hasil

if st.button("🎙️ Buat Semua Suara", type="primary") and cerita_penuh.strip():
    bagian_naskah = pisahkan_naskah(cerita_penuh)
    
    if not bagian_naskah:
        st.warning("⚠️ Format naskah salah. Gunakan [NAMA KARAKTER] di baris baru.")
    else:
        st.success(f"✅ Ditemukan {len(bagian_naskah)} bagian naskah")
        if nama_pembuat:
            st.info(f"✍️ Cerita oleh: **{nama_pembuat}**")
        
        for idx, (nama, teks) in enumerate(bagian_naskah, 1):
            st.markdown("---")
            suara_tts = peta_suara.get(nama, "id-ID-ArdiNeural")
            nama_suara = "Ardi 🧑" if "Ardi" in suara_tts else "Gadis 👩"
            
            with st.spinner(f"Membuat suara {nama}..."):
                audio_data = asyncio.run(buat_suara(teks, suara_tts))
            
            st.markdown(f"**{idx}. {nama}** — ({nama_suara})")
            st.write(teks)
            st.audio(audio_data, format="audio/mp3")
            
            nama_file = f"{idx}_{nama.lower()}_suara.mp3"
            st.download_button(f"📥 Unduh {nama}", io.BytesIO(audio_data), 
                file_name=nama_file, mime="audio/mpeg", key=f"btn_{idx}")
        
        st.markdown("---")
        st.success("🎉 Semua suara selesai dibuat!")
        st.info("💡 Gabungkan semua file MP3 di CapCut sesuai urutan cerita")

st.divider()
st.caption("💡 Cerita: Bima dan Burung Kecil • Karya kamu sendiri")
