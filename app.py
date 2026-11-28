import streamlit as st
from PIL import Image, ImageDraw
import edge_tts
import asyncio
import io

st.set_page_config(page_title="📖 Satu Cerita", page_icon="🎬")
st.title("📖 Satu Cerita")
st.divider()

cerita = st.text_area("Tulis Ceritamu:", height=150,
    value="Di sebuah desa kecil, hiduplah seorang pemuda bernama Bima...")

st.subheader("🖼️ Tambahkan Gambar")
st.info("💡 Cari gambar gratis di: **pexels.com** • **pixabay.com** • **unsplash.com**")
gambar_upload = st.file_uploader("Unggah gambar", type=["jpg", "jpeg", "png"])

st.subheader("📸 Kredit Foto")
fotografer = st.text_input("Nama fotografer")
sumber = st.text_input("Sumber gambar", value="Pexels")
link_sumber = st.text_input("Link ke halaman foto (opsional)")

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
                draw.text((300, 900), "Satu Cerita", fill="white")
            
            img_buf = io.BytesIO()
            gambar.save(img_buf, format='JPEG')
            img_buf.seek(0)
            st.image(img_buf, caption="🖼️ Gambar Cerita", use_container_width=True)
            
            # 📸 TAMPILAN KREDIT YANG JELAS
            st.markdown("---")
            st.info("📸 **Informasi Hak Cipta:**")
            
            if fotografer and sumber and link_sumber:
                st.markdown(f"📷 Foto oleh **[{fotografer}]({link_sumber})**")
                st.markdown(f"🌐 Sumber: **[{sumber}]({link_sumber})**")
                st.caption("📝 Lisensi: Bebas digunakan untuk keperluan pribadi dan komersial tanpa perlu izin.")
            elif fotografer and sumber:
                st.markdown(f"📷 Foto oleh **{fotografer}** — **{sumber}**")
                st.caption("📝 Lisensi: Bebas digunakan untuk keperluan pribadi dan komersial.")
            elif sumber:
                st.markdown(f"🌐 Sumber: **{sumber}**")
                st.caption("📝 Lisensi: Bebas digunakan untuk keperluan pribadi dan komersial.")
            else:
                st.markdown("📝 Gambar bebas hak cipta — untuk ilustrasi cerita saja")
            
            # Buat suara
            audio_data = asyncio.run(buat_suara(cerita))
            st.audio(audio_data, format="audio/mp3")
            st.success("🎉 Selesai!")
            
            st.download_button("🖼️ Unduh Gambar", img_buf, 
                file_name="gambar_cerita.jpg", mime="image/jpeg")
            st.download_button("🎙️ Unduh Suara", io.BytesIO(audio_data), 
                file_name="suara_cerita.mp3", mime="audio/mpeg")
            
            st.info("💡 Gabungkan gambar + suara di CapCut/InShot di HP kamu!")
    
    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")

st.divider()
st.caption("📸 Foto dari Pexels, Pixabay, atau Unsplash — bebas digunakan sesuai ketentuan masing-masing")
                
