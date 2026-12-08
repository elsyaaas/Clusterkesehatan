import glob
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Klaster Provinsi Berdasarkan Sarana Kesehatan Desa",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Sembunyikan header, footer, dan menu bawaan Streamlit agar lebih lega di HP
st.markdown(
    """
    <style>
    #MainMenu, header, footer {visibility: hidden; height: 0;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {border: none; width: 100%;}
    </style>
    """,
    unsafe_allow_html=True,
)

# Cari file .html apa pun namanya di folder yang sama
files = sorted(glob.glob("*.html"))

if not files:
    st.error("File .html tidak ditemukan. Upload file HTML ke folder yang sama dengan app.py.")
else:
    with open(files[0], "r", encoding="utf-8") as f:
        html = f.read()
    # Naikkan height kalau tampilan terpotong di bawah
    components.html(html, height=1200, scrolling=True)
