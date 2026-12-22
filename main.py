import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

# 페이지 기본 설정 (전체 화면 레이아웃)
st.set_page_config(
    page_title="ㅡㅡ⋆｡˚☆˚｡⋆ㅡㅡ",
    page_icon="☆",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Streamlit 기본 여백 · 헤더 숨기기
st.markdown(
    """
    <style>
      #MainMenu, header, footer { visibility: hidden; }
      .block-container { padding: 0 !important; max-width: 100% !important; }
      iframe { display: block; width: 100vw !important; height: 100vh !important; border: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

# 같은 폴더의 index.html 파일을 읽어서 렌더링
html_path = Path(__file__).parent / "index.html"
html_code = html_path.read_text(encoding="utf-8")

components.html(html_code, height=900, scrolling=True)
