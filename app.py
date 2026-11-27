11.28 04.50
app.py
import streamlit as st
from PIL import Image
import edge_tts
import nest_asyncio
import asyncio
from moviepy.editor import ImageClip, AudioFileClip

st.set_page_config(page_title=" Cerita Jadi Video", page_icon="")
st.title(" Cerita Jadi Video")
st.divider()

nest_asyncio.apply()

cerita = st.text_area("Tulis Ceritamu:", height=180,
    value="Masukkan cerita kamu di sini...")

if st.button(" BUAT VIDEO", type="primary") and cerita.strip():
    with st.status("Memproses...", expanded=True):
        
        st.write(" Menyimpan naskah...")
        with open("naskah.txt", "w", encoding="utf-8") as f:
            f.write(cerita)
        
        st.write("️ Membuat suara...")
        voice = "id-ID-ArdiNeural"
        communicate = edge_tts.Communicate(cerita, voice)
        asyncio.get_event_loop().run_until_complete(communicate.save("suara.mp3"))
        
        st.write("️ Membuat latar...")
        lebar, tinggi = 1080, 1920
        gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
        gambar.save("latar.jpg")
        
        st.write(" Menggabungkan jadi video...")
        audio = AudioFileClip("suara.mp3")
        durasi = audio.duration
        img_clip = ImageClip("latar.jpg").set_duration(durasi)
        video = img_clip.set_audio(audio)
        video.write_videofile("hasil_video.mp4", fps=24, codec="libx264")
        audio.close()
        video.close()
        
        st.success(" Video selesai!")
    
    with open("hasil_video.mp4", "rb") as f:
        st.download_button(" Klik untuk Unduh Video", f, file_name="cerita_video.mp4", mime="video/mp4")

st.divider()
st.info(" Tulis cerita → klik tombol → tunggu → unduh videonya!")

