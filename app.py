import streamlit as st
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans

# 1. Konfigurasi Halaman & Tema Custom (Cute Pastel Blue)
st.set_page_config(
    page_title="PikoPalette - Cute Color Extractor",
    page_icon="🎨",
    layout="centered"
)

# Custom CSS untuk tampilan imut, bulat, pastel, NO glassmorphism
st.markdown("""
    <style>
    /* Mengubah font dan background utama */
    @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;600;700&display=swap');
    
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Quicksand', sans-serif;
        background-color: #EBF4F6; /* Biru pastel super lembut */
        color: #4A5568;
    }
    
    /* Header & Judul */
    .title-container {
        text-align: center;
        padding: 20px;
    }
    .main-title {
        color: #5271FF; /* Biru pastel cerah */
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 5px;
        text-shadow: 2px 2px #FFFFFF;
    }
    .subtitle {
        color: #7B92FF;
        font-size: 1.2rem;
        margin-bottom: 25px;
    }
    
    /* Card Konten (Flat soft card, anti-glassmorphism) */
    div[data-testid="stVerticalBlock"] > div {
        background-color: #FFFFFF;
        border-radius: 24px;
        padding: 10px;
        box-shadow: 0px 8px 16px rgba(173, 196, 228, 0.4);
    }
    
    /* Area Upload File */
    section[data-testid="stFileUploadDropzone"] {
        border: 3px dashed #B3C5FF !important;
        background-color: #F3F6FF !important;
        border-radius: 20px !important;
    }
    section[data-testid="stFileUploadDropzone"] h2 {
        color: #5271FF !important;
        font-family: 'Quicksand', sans-serif;
    }
    
    /* Tombol/Button Streamlit */
    .stButton>button {
        background-color: #FFB7B2 !important; /* Sentuhan pink/coral pastel yang imut */
        color: white !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        border-radius: 15px !important;
        border: none !important;
        padding: 10px 25px !important;
        box-shadow: 0px 4px 0px #E5938E !important; /* Efek pop-out imut */
        transition: all 0.2s ease;
        width: 100%;
    }
    .stButton>button:hover {
        transform: translateY(2px);
        box-shadow: 0px 2px 0px #E5938E !important;
    }
    
    /* Kotak Hasil Warna */
    .color-box {
        height: 80px;
        border-radius: 16px;
        margin-bottom: 8px;
        box-shadow: inset 0 0 10px rgba(0,0,0,0.05);
    }
    .color-text {
        text-align: center;
        font-weight: 600;
        font-size: 0.9rem;
        color: #4A5568;
        background: #F0F4F8;
        border-radius: 8px;
        padding: 2px 5px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Fungsi AI untuk Ekstrak Warna Dominan (K-Means)
def extract_dominant_colors(image, num_colors=5):
    # Ubah ukuran gambar agar proses clustering lebih cepat
    img = image.resize((150, 150))
    img_np = np.array(img)
    
    # Ambil hanya channel RGB (buang alpha channel jika ada)
    if img_np.shape[2] == 4:
        img_np = img_np[:, :, :3]
        
    pixels = img_np.reshape(-1, 3)
    
    # Menggunakan algoritma K-Means untuk mengelompokkan warna
    kmeans = KMeans(n_clusters=num_colors, random_state=42, n_init=10)
    kmeans.fit(pixels)
    
    # Ambil nilai RGB dari pusat cluster
    colors = kmeans.cluster_centers_.astype(int)
    
    # Konversi ke format Hex Code
    hex_colors = [f"#{row[0]:02x}{row[1]:02x}{row[2]:02x}".upper() for row in colors]
    return hex_colors

# 3. Tampilan Aplikasi (UI)
st.markdown("""
    <div class="title-container">
        <h1 class="main-title">✨ PikoPalette ✨</h1>
        <p class="subtitle">Yuk, cari 5 warna paling dominan dari foto kamu! 🎀</p>
    </div>
""", unsafe_allow_html=True)

# Komponen Upload Gambar
uploaded_file = st.file_uploader("Upload gambarmu di sini ya!!💕", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    
    # Tampilkan gambar yang di-upload
    st.image(image, caption="Gambar kamu berhasil diupload! 🌟", use_container_width=True)
    
    # Tombol Ekstrak Warna
    if st.button("Generate Palet Warna 🦄"):
        with st.spinner("Tunggu sebentar ya, AI lagi membaca warnanya... 🕒"):
            # Panggil fungsi AI
            palette = extract_dominant_colors(image, num_colors=5)
            
        st.success("Yuuuhuuu! Ini dia 5 warna dominannya: 🛍️")
        
        # Tampilkan hasil palet warna dalam susunan kolom yang rapi
        cols = st.columns(5)
        for i, color in enumerate(palette):
            with cols[i]:
                st.markdown(f'<div class="color-box" style="background-color: {color};"></div>', unsafe_allow_html=True)
                st.markdown(f'<div class="color-text"><code>{color}</code></div>', unsafe_allow_html=True)
else:
    # Tampilan placeholder saat belum ada gambar
    st.info("💡 Tips: Masukkan foto pemandangan, outfit, atau film favoritmu untuk melihat kombinasi warnanya!")