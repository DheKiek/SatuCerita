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

# 🎙️ Pilihan Suara
st.subheader("🎙️ Pilih Suara")
pilihan_suara = st.selectbox("Pilih jenis suara", 
    ["🧑 Ardi — Suara Pria", 
     "👩 Gadis — Suara Wanita"])

# Tetapkan suara yang dipilih
if "Ardi" in pilihan_suara:
    voice = "id-ID-ArdiNeural"
else:
    voice = "id-ID-GadisNeural"

async def buat_suara(teks, suara_tts):
    communicate = edge_tts.Communicate(teks, suara_tts)
    audio_data = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_data += chunk["data"]
    return audio_data

if st.button("🎙️ Buat Hasil", type="primary") and cerita.strip():
    try:
        with st.spinner("Sedang memproses..."):
            
            # Tampilkan suara yang dipilih
            st.info(f"🎙️ Menggunakan: **{pilihan_suara}**")
            
            # Buat gambar latar
            lebar, tinggi = 1080, 1920
            gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
            draw = ImageDraw.Draw(gambar)
            draw.text((400, 900), "Satu Cerita", fill="white")
            
            img_buf = io.BytesIO()
            gambar.save(img_buf, format='JPEG')
            img_buf.seek(0)
            
            st.image(img_buf, caption="Latar Cerita")
            
            # Buat suara
            audio_data = asyncio.run(buat_suara(cerita, voice))
            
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
st.caption("💡 Tulis cerita → pilih suara → tekan tombol → unduh hasilnya → gabungkan di HP")

            
            st.image(img_buf, caption="Latar Cerita")
            
            # Buat suara
            audio_data = asyncio.run(buat_suara(cerita))
            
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
