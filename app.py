import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import edge_tts
import asyncio
import io

st.set_page_config(page_title="📖 Satu Cerita", page_icon="🎬")
st.title("📖 Satu Cerita")
st.divider()

# ✍️ Judul Cerita
st.subheader("📝 Judul Cerita")
judul = st.text_input("Masukkan judul cerita", value="Kejayaan Majapahit")

# 🖼️ Unggah Gambar
st.subheader("🖼️ Gambar Latar")
st.info("💡 Cari gambar gratis di: pexels.com → unduh → unggah di sini")
gambar_upload = st.file_uploader("Unggah gambar latar", type=["jpg", "jpeg", "png"])

# 📜 Naskah
st.subheader("📜 Isi Cerita")
cerita = st.text_area("Tulis naskah ceritamu di sini:", height=180,
    value="Di sebuah desa kecil, hiduplah seorang pemuda bernama Bima...")

# 🎙️ Pilihan Suara
st.subheader("🎙️ Pilih Suara")
pilihan_suara = st.selectbox("Pilih jenis suara", 
    ["🧑 Ardi — Suara Pria", 
     "👩 Gadis — Suara Wanita"])

voice = "id-ID-ArdiNeural" if "Ardi" in pilihan_suara else "id-ID-GadisNeural"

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
            
            st.info(f"🎙️ Menggunakan: **{pilihan_suara}**")
            
            # 🖼️ Siapkan gambar
            lebar, tinggi = 1080, 1920
            if gambar_upload:
                gambar = Image.open(gambar_upload).resize((lebar, tinggi))
            else:
                gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
            
            draw = ImageDraw.Draw(gambar)
            
            # Garis dekorasi
            draw.line([(150, 500), (lebar-150, 500)], fill='white', width=6)
            
            # 📝 Tulis JUDUL — pakai cara paling aman & jelas
            font = ImageFont.load_default()
            
            # Tulis judul beberapa kali supaya terlihat lebih tebal dan jelas
            bbox = draw.textbbox((0, 0), judul, font=font)
            teks_lebar = bbox[2] - bbox[0]
            x_posisi = (lebar - teks_lebar) // 2
            
            # Bayangan hitam agar tulisan terlihat jelas di atas gambar apa pun
            draw.text((x_posisi - 2, 598), judul, fill="black", font=font)
            draw.text((x_posisi + 2, 602), judul, fill="black", font=font)
            draw.text((x_posisi, 600), judul, fill="white", font=font)
            
            draw.line([(150, 760), (lebar-150, 760)], fill='white', width=6)
            
            img_buf = io.BytesIO()
            gambar.save(img_buf, format='JPEG')
            img_buf.seek(0)
            
            st.image(img_buf, caption=f"📖 {judul}", use_container_width=True)
            
            # Buat suara
            audio_data = asyncio.run(buat_suara(cerita, voice))
            st.audio(audio_data, format="audio/mp3")
            st.success("✅ Selesai!")
            
            nama_file = judul.replace(" ", "_")
            st.download_button("🖼️ Unduh Gambar Cover", img_buf, 
                file_name=f"{nama_file}_cover.jpg", mime="image/jpeg")
            st.download_button("🎙️ Unduh Suara MP3", io.BytesIO(audio_data), 
                file_name=f"{nama_file}_suara.mp3", mime="audio/mpeg")
    
    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")

st.divider()
st.caption("💡 Alur: Tulis judul → cari gambar → unggah → tulis cerita → unduh hasil")
