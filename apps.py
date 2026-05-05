# Install streamlit dan pyngrok
#!pip install streamlit pyngrok --quiet

# Simpan aplikasi streamlit ke apps.py
with open('apps.py', 'w') as f:
    f.write
import streamlit as st
import pandas as pd

# Cache data agar tidak perlu diload ulang setiap kali ada interaksi
@st.cache_data
def load_data():
    # Pastikan file netflix_titles.csv berada di folder yang sama (terupload di Colab)
    df = pd.read_csv('netflix_titles.csv')
    return df

def main():
    st.set_page_config(page_title="Netflix Data Explorer", layout="wide")
    st.title("🎬 Aplikasi Eksplorasi Data Netflix")
    st.write("Gunakan menu di sebelah kiri untuk memfilter data film dan acara TV Netflix.")

    # Load dataset
    df = load_data()

    # --- SIDEBAR UNTUK FILTER ---
    st.sidebar.header("Filter Data")
    
    # Filter Tipe (Movie / TV Show)
    pilihan_tipe = st.sidebar.selectbox("Pilih Tipe Tayangan:", ["Semua", "Movie", "TV Show"])
    
    # Filter Tahun Rilis menggunakan Slider
    min_year = int(df['release_year'].min())
    max_year = int(df['release_year'].max())
    rentang_tahun = st.sidebar.slider("Rentang Tahun Rilis:", min_year, max_year, (2010, max_year))

    # --- PROSES FILTERING ---
    filtered_df = df[(df['release_year'] >= rentang_tahun[0]) & (df['release_year'] <= rentang_tahun[1])]
    
    if pilihan_tipe != "Semua":
        filtered_df = filtered_df[filtered_df['type'] == pilihan_tipe]

    # Pencarian Judul
    search_query = st.text_input("🔍 Cari Judul Spesifik:")
    if search_query:
        # Filter berdasarkan string judul (case-insensitive)
        filtered_df = filtered_df[filtered_df['title'].str.contains(search_query, case=False, na=False)]

    # --- TAMPILAN UTAMA ---
    st.success(f"Menampilkan {len(filtered_df)} tayangan berdasarkan filter.")
    
    # Tampilkan dataframe yang sudah difilter
    st.dataframe(filtered_df, use_container_width=True)

if __name__ == "__main__":
    main()
# Jalankan streamlit dengan expose port pakai ngrok
from pyngrok import ngrok

ngrok.set_auth_token("3DHmxKNmbitjA4RgB9ARZLjVvSL_HLEP5ALv8XUyPAUsx4wQ") 

public_url = ngrok.connect(8501)
print(f"Streamlit app bisa diakses di:\n{public_url}")

#!streamlit run apps.py &>/dev/null&