from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Rakul's Quiz & Madlib v2",
    page_icon="💖",
    layout="centered",
)

st.markdown(
    """
    <style>
      .block-container {
        padding-top: 0.75rem !important;
        padding-bottom: 0.75rem !important;
        max-width: 760px !important;
      }
      header[data-testid="stHeader"] {
        background: transparent;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).parent / "index.html"
html = html_path.read_text(encoding="utf-8")

components.html(html, height=1250, scrolling=True)
