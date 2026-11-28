from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
HTML_FILE = ROOT / "mpl.html"

st.set_page_config(
    page_title="MPL Coach Simulator",
    page_icon="🏆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      #MainMenu, footer, header, [data-testid="stToolbar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"] {
        display: none !important;
      }
      .stApp, [data-testid="stAppViewContainer"], section.main,
      .block-container { background: #090d16 !important; }
      .block-container { padding: 0 !important; max-width: 100% !important; }
      iframe { border: 0 !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

if not HTML_FILE.is_file():
    st.error("File mpl.html tidak ditemukan. Pastikan mpl.html berada satu folder dengan app.py.")
    st.stop()

html = HTML_FILE.read_text(encoding="utf-8")
components.html(html, height=1100, scrolling=True)
