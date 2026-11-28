import streamlit as st
from PIL import Image, ImageDraw
import edge_tts
import asyncio
import io
import requests

st.set_page_config(page_title="📖 Satu Cerita", page_icon="🎬")
st.title("📖 Satu Cerita")
st.divider()

# 🔑 Masukkan API Key Pexels kamu di sini
PEXELS_API_KEY = st.text_input("Masukkan API Key Pexels kamu", type="password",
    help="Dapatkan gratis di pexels.com/api/new/")

cerita = st.text_area("Tulis Ceritamu:", height=150,
    value="Di sebuah desa kecil, hiduplah seorang pemuda bernama Bima...")

kata_kunci = st.text_input("🖼️ Kata kunci gambar", 
    help="Contoh: desa, gunung, hutan, pemuda")

async def buat_suara(teks):
    voice = "id-ID-ArdiNeural"
    communicate = edge_tts.Communicate(teks, voice)
    audio_data = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_data += chunk["data"]
    return audio_data

def cari_gambar_pexels(kata, api_key):
    if not api_key:
        return None, "Masukkan API Key dulu ya"
    url = "https://api.pexels.com/v1/search"
    headers = {"Authorization": api_key}
    params = {"query": kata, "per_page": 1, "orientation": "portrait"}
    try:
        res = requests.get(url, headers=headers, params=params)
        if res.status_code == 200:
            data = res.json()
            if data["photos"]:
                foto_url = data["photos"][0]["src"]["large"]
                foto_res = requests.get(foto_url)
                return Image.open(io.BytesIO(foto_res.content)), "✅ Gambar ditemukan!"
            return None, "Gambar tidak ditemukan, coba kata kunci lain"
        return None, f"Error: Kode {res.status_code}"
    except Exception as e:
        return None, f"Error: {str(e)}"

if st.button("🎙️ Buat Hasil", type="primary") and cerita.strip():
    try:
        with st.spinner("Sedang memproses..."):
            
            # Cari gambar kalau ada kata kunci
            gambar = None
            if kata_kunci and PEXELS_API_KEY:
                gambar, pesan = cari_gambar_pexels(kata_kunci, PEXELS_API_KEY)
                st.info(pesan)
            
            # Kalau tidak ada gambar, pakai latar default
            if gambar is None:
                lebar, tinggi = 1080, 1920
                gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
                draw = ImageDraw.Draw(gambar)
                draw.text((350, 900), "Satu Cerita", fill="white")
            
            img_buf = io.BytesIO()
            gambar.save(img_buf, format='JPEG')
            img_buf.seek(0)
            st.image(img_buf, caption="🖼️ Gambar Cerita", use_container_width=True)
            
            # Buat suara
            audio_data = asyncio.run(buat_suara(cerita))
            st.audio(audio_data, format="audio/mp3")
            st.success("🎉 Selesai!")
            
            st.download_button("🖼️ Unduh Gambar", img_buf, 
                file_name="gambar_cerita.jpg", mime="image/jpeg")
            st.download_button("🎙️ Unduh Suara", io.BytesIO(audio_data), 
                file_name="suara_cerita.mp3", mime="audio/mpeg")
            
            st.info("💡 Gabungkan di CapCut/InShot di HP kamu!")
    
    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")

st.divider()
st.caption("📸 Gambar disediakan oleh Pexels — Gratis untuk digunakan")
