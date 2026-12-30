from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Rakul's Quiz & Madlib v2",
    page_icon="💖",
    layout="wide",
)

st.markdown(
    """
    <style>
      .stApp, .main, .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
        width: 100% !important;
        background: #140820 !important;
      }
      header[data-testid="stHeader"], #MainMenu, footer {
        display: none !important;
      }
      iframe {
        width: 100% !important;
        border: none !important;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "index.html"
html = html_path.read_text(encoding="utf-8")

components.html(html, height=1050, scrolling=True)
