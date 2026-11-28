import streamlit as st
from PIL import Image, ImageDraw
import edge_tts
import asyncio
import io

st.set_page_config(page_title="📖 Satu Cerita", page_icon="🎬")
st.title("📖 Satu Cerita")
st.divider()

cerita = st.text_area("Tulis Ceritamu:", height=180,
    value="Di sebuah desa kecil, hiduplah seorang pemuda bernama Bima...")

if st.button("🎙️ Buat Hasil", type="primary") and cerita.strip():
    try:
        with st.spinner("Sedang memproses..."):
            
            # 1. Buat gambar latar di memori (tanpa simpan ke file)
            lebar, tinggi = 1080, 1920
            gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
            draw = ImageDraw.Draw(gambar)
            draw.text((400, 900), "Satu Cerita", fill="white")
            
            # Simpan gambar ke memori
            img_buf = io.BytesIO()
            gambar.save(img_buf, format='JPEG')
            img_buf.seek(0)
            
            st.image(img_buf, caption="Latar Cerita")
            
            # 2. Buat suara
            voice = "id-ID-ArdiNeural"
            communicate = edge_tts.Communicate(cerita, voice)
            audio_data = b""
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    audio_data += chunk["data"]
            
            # Tampilkan dan unduh
            st.audio(audio_data, format="audio/mp3")
            st.success("✅ Selesai!")
            
            st.download_button("🖼️ Unduh Gambar Latar", img_buf, 
                file_name="latar_cerita.jpg", mime="image/jpeg")
            st.download_button("🎙️ Unduh Suara MP3", io.BytesIO(audio_data), 
                file_name="suara_cerita.mp3", mime="audio/mpeg")
            
            st.info("💡 Gabungkan kedua file ini di aplikasi editor video di HP kamu")
    
    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")
        st.info("Coba tekan tombol lagi ya")

st.divider()
st.caption("💡 Tulis cerita → tekan tombol → unduh hasilnya → gabungkan di HP")
