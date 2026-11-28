import streamlit as st
from PIL import Image
import edge_tts
import nest_asyncio
import asyncio
import os
import base64

st.set_page_config(page_title="📖 Satu Cerita", page_icon="🎬")
st.title("📖 Satu Cerita")
st.divider()

nest_asyncio.apply()

cerita = st.text_area("Tulis Ceritamu:", height=180,
    value="Di sebuah desa kecil, hiduplah seorang pemuda bernama Bima...")

if st.button("🎙️ Buat Suara & Latar Dulu", type="primary") and cerita.strip():
    with st.status("Memproses...", expanded=True):
        
        st.write("📝 Menyimpan naskah...")
        with open("naskah.txt", "w", encoding="utf-8") as f:
            f.write(cerita)
        
        st.write("🎙️ Membuat suara...")
        voice = "id-ID-ArdiNeural"
        communicate = edge_tts.Communicate(cerita, voice)
        asyncio.get_event_loop().run_until_complete(communicate.save("suara.mp3"))
        
        st.write("🖼️ Membuat latar...")
        lebar, tinggi = 1080, 1920
        gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
        from PIL import ImageDraw
        draw = ImageDraw.Draw(gambar)
        for y in range(tinggi//2 - 60, tinggi//2 + 60, 30):
            draw.line([(150, y), (lebar-150, y)], fill='#ffffff', width=5)
        gambar.save("latar.jpg")
        
        st.success("✅ Semua file siap!")
        st.info("💡 Karena keterbatasan sistem, unduh file di bawah lalu gabungkan di HP kamu")
        
        # Tampilkan gambar
        st.image("latar.jpg", caption="Latar Video")
        
        # Unduh Suara
        with open("suara.mp3", "rb") as f:
            st.audio(f, format="audio/mp3")
            st.download_button("🎙️ Unduh Suara MP3", f, file_name="suara_cerita.mp3")
        
        st.caption("📱 Gabungkan gambar + suara di aplikasi editor video di HP kamu")

st.divider()
st.info("💡 Tulis cerita → klik tombol → unduh suara → gabungkan dengan gambar di HP")

