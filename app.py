import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import edge_tts
import asyncio
import io

st.set_page_config(page_title="📖 Satu Cerita", page_icon="🎬")
st.title("📖 Satu Cerita")
st.divider()

# ✍️ Kolom Judul
st.subheader("📝 Judul Cerita")
judul = st.text_input("Masukkan judul cerita", value="Cerita Saya")

# 📜 Kolom Naskah
st.subheader("📜 Isi Cerita")
cerita = st.text_area("Tulis naskah ceritamu di sini:", height=180,
    value="contoh : Di sebuah desa kecil, hiduplah seorang pemuda bernama Bima...")

# 🎙️ Pilihan Suara
st.subheader("🎙️ Pilih Suara")
pilihan_suara = st.selectbox("Pilih jenis suara", 
    ["🧑 Ardi — Suara Pria", 
     "👩 Gadis — Suara Wanita"])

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
            
            st.info(f"🎙️ Menggunakan: **{pilihan_suara}**")
            
            # 🖼️ Buat gambar dengan JUDUL BESAR
            lebar, tinggi = 1080, 1920
            gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
            draw = ImageDraw.Draw(gambar)
            
            # Garis dekorasi atas
            draw.line([(150, 400), (lebar-150, 400)], fill='#4ecdc4', width=6)
            
         # 📝 Tulis JUDUL dengan huruf besar
        #    try:
        #        # Coba pakai font sistem
         #       font_judul = #ImageFont.truetype("DejaVuSans-Bold.ttf", 130)
#                font_sub = #ImageFont.truetype("DejaVuSans.ttf", 55)
 #           except:
                # Kalau tidak ada font, pakai #font default
  #              font_judul = #ImageFont.load_default()
   #             font_sub = #ImageFont.load_default()-->

# ✅ Pakai cara yang lebih jelas dan tebal
# Karena font bawaan terbatas ukurannya, kita perjelas tampilannya
#font_judul = ImageFont.load_default()
#ukuran_teks = judul

# Gaya tulisan: warna putih tebal dengan bayangan hitam agar terlihat jelas
bbox = draw.textbbox((0, 0), ukuran_teks, font=font_judul)
teks_lebar = bbox[2] - bbox[0]
x_posisi = (lebar - teks_lebar) // 2

# Tulis bayangan dulu (agar teks terlihat tebal)
draw.text((x_posisi - 3, 597), ukuran_teks, fill="black", font=font_judul)
draw.text((x_posisi + 3, 603), ukuran_teks, fill="black", font=font_judul)
draw.text((x_posisi, 600), ukuran_teks, fill="white", font=font_judul)

            
            # Hitung posisi agar judul di tengah
            bbox = draw.textbbox((0, 0), judul, font=font_judul)
            teks_lebar = bbox[2] - bbox[0]
            x_posisi = (lebar - teks_lebar) // 2
            
            # Tulis judul
            draw.text((x_posisi, 600), judul, fill="white", font=font_judul)
            
            # Garis dekorasi bawah
            draw.line([(150, 780), (lebar-150, 780)], fill='#4ecdc4', width=6)
            
            # Tulis "Satu Cerita" di bawah
            bbox_sub = draw.textbbox((0, 0), "Satu Cerita", font=font_sub)
            lebar_sub = bbox_sub[2] - bbox_sub[0]
            x_sub = (lebar - lebar_sub) // 2
            draw.text((x_sub, 850), "Satu Cerita", fill="#cccccc", font=font_sub)
            
            img_buf = io.BytesIO()
            gambar.save(img_buf, format='JPEG')
            img_buf.seek(0)
            
            st.image(img_buf, caption=f"📖 {judul}", use_container_width=True)
            
            # Buat suara
            audio_data = asyncio.run(buat_suara(cerita, voice))
            
            st.audio(audio_data, format="audio/mp3")
            st.success("✅ Selesai!")
            
            nama_file_gambar = f"{judul.replace(' ', '_')}_cover.jpg"
            nama_file_suara = f"{judul.replace(' ', '_')}_suara.mp3"
            
            st.download_button("🖼️ Unduh Gambar Cover", img_buf, 
                file_name=nama_file_gambar, mime="image/jpeg")
            st.download_button("🎙️ Unduh Suara MP3", io.BytesIO(audio_data), 
                file_name=nama_file_suara, mime="audio/mpeg")
            
            st.info("💡 Gabungkan gambar + suara di aplikasi editor video di HP kamu")
    
    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")
        st.info("Coba tekan tombol lagi ya")

st.divider()
st.caption("💡 Langkah: Tulis judul → tulis cerita → pilih suara → tekan tombol → unduh hasilnya")
