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
st.info("💡 Cari gambar gratis di: **pexels.com** atau **pixabay.com**")
gambar_upload = st.file_uploader("Unggah gambar yang sesuai dengan cerita", 
    type=["jpg", "jpeg", "png"])

# Kredit foto
st.subheader("📸 Informasi Foto")
sumber_foto = st.text_input("Sumber foto (contoh: Pexels)", value="Pexels")
fotografer = st.text_input("Nama fotografer (jika ada)")
link_sumber = st.text_input("Link ke foto/sumber (opsi)")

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
                st.success("✅ Gambar dimuat!")
            else:
                lebar, tinggi = 1080, 1920
                gambar = Image.new('RGB', (lebar, tinggi), color='#16213e')
                draw = ImageDraw.Draw(gambar)
                draw.text((300, 900), "Satu Cerita", fill="white")
            
            img_buf = io.BytesIO()
            gambar.save(img_buf, format='JPEG')
            img_buf.seek(0)
            st.image(img_buf, caption="🖼️ Gambar Cerita", use_container_width=True)
            
            # Tampilkan kredit
            if fotografer or sumber_foto:
                st.markdown("---")
                st.markdown("📸 **Kredit Foto:**")
                if fotografer and link_sumber:
                    st.markdown(f"Foto oleh **[{fotografer}]({link_sumber})** di **{sumber_foto}**")
                elif fotografer:
                    st.markdown(f"Foto oleh **{fotografer}** — {sumber_foto}")
                else:
                    st.markdown(f"Sumber: **{sumber_foto}**")
                st.caption("Foto disediakan bebas hak cipta untuk penggunaan")
            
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
st.caption("📸 Cari gambar gratis di: pexels.com • pixabay.com • unsplash.com")
                
