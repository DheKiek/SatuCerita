import streamlit as st
from PIL import Image, ImageDraw
import edge_tts
import asyncio
import io

st.set_page_config(page_title="📖 Satu Cerita", page_icon="🎬")
st.title("📖 Satu Cerita")
st.divider()

cerita = st.text_area("Tulis Ceritamu:", height=200,
    value="""Di sebuah desa kecil, hiduplah seorang pemuda bernama Bima.
Ia tinggal bersama ibunya yang sederhana di sebuah rumah kayu di pinggir hutan.
Setiap hari, Bima pergi ke hutan untuk mengumpulkan kayu bakar, lalu menjualnya di pasar desa.
Meski hidup sederhana, Bima selalu bersyukur dan dikenal sebagai pemuda yang rajin serta berhati lembut.

Suatu hari, saat sedang berjalan pulang dari hutan, ia mendengar suara rintihan halus dari balik semak-semak.
Didekatinya sumber suara itu, dan ternyata ada seekor burung kecil yang sayapnya terluka.
Bima dengan lembut mengangkat burung itu dan membawanya pulang untuk diobati.""")

st.subheader("🖼️ Tambahkan Gambar")
gambar_upload = st.file_uploader("Unggah gambar", type=["jpg", "jpeg", "png"])

st.subheader("📸 Kredit Foto")
fotografer = st.text_input("Nama fotografer")

async def buat_suara(teks):
    voice = "id-ID-ArdiNeural"
    communicate = edge_tts.Communicate(teks, voice)
    audio_data = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_data += chunk["data"]
    return audio_data

if st.button("🎙️ Buat Hasil", type="primary") and cerita.strip():
    try:
        with st.spinner("Sedang memproses..."):
            
            # Tampilkan gambar
            if gambar_upload is not None:
                gambar = Image.open(gambar_upload)
            else:
                lebar, tinggi = 1080, 1920
                gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
                draw = ImageDraw.Draw(gambar)
                draw.text((250, 900), "Satu Cerita", fill="white")
            
            img_buf = io.BytesIO()
            gambar.save(img_buf, format='JPEG')
            img_buf.seek(0)
            st.image(img_buf, caption="🖼️ Gambar Cerita", use_container_width=True)
            
            # 📸 Kredit fotografer
            st.markdown("---")
            if fotografer:
                st.info(f"📷 Foto oleh: **{fotografer}**")
            
            # 📜 Tampilkan naskah
            st.markdown("---")
            st.subheader("📜 Naskah Cerita")
            st.write(cerita)
            
            # Buat suara
            audio_data = asyncio.run(buat_suara(cerita))
            st.audio(audio_data, format="audio/mp3")
            st.success("🎉 Selesai!")
            
            st.download_button("🖼️ Unduh Gambar", img_buf, 
                file_name="gambar_cerita.jpg", mime="image/jpeg")
            st.download_button("🎙️ Unduh Suara", io.BytesIO(audio_data), 
                file_name="suara_cerita.mp3", mime="audio/mpeg")
    
    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")

st.divider()
st.caption("💡 Cerita: Bima dan Burung Kecil")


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
