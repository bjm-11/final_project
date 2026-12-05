
# app.py

import streamlit as st

st.set_page_config(
    page_title="English Learning Center",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 English Learning Center")
st.subheader("Greetings Around the World")

st.write(
    "세계 여러 나라의 인사 문화를 영어로 배우면서 "
    "단어, 독해, 문법 실력을 함께 키워보세요!"
)

st.divider()

st.markdown("## Choose Your Learning Level")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.markdown("### 🐣 Elementary")
        st.markdown("**초등학교 과정**")
        st.write("기초 단어와 쉬운 영어 문장을 학습합니다.")
        st.markdown("- Word Learning")
        st.markdown("- Reading")
        st.markdown("- Grammar")
        st.page_link(
            "pages/1_Elementary.py",
            label="초등학교 학습 시작하기",
            icon="📘",
            use_container_width=True
        )

with col2:
    with st.container(border=True):
        st.markdown("### 🌱 Middle School")
        st.markdown("**중학교 과정**")
        st.write("중급 어휘와 다양한 문법 구조를 학습합니다.")
        st.markdown("- Word Learning")
        st.markdown("- Reading")
        st.markdown("- Grammar")
        st.page_link(
            "pages/2_Middle.py",
            label="중학교 학습 시작하기",
            icon="📗",
            use_container_width=True
        )

with col3:
    with st.container(border=True):
        st.markdown("### 🎓 High School")
        st.markdown("**고등학교 과정**")
        st.write("심화 어휘와 복잡한 영어 문장을 분석합니다.")
        st.markdown("- Word Learning")
        st.markdown("- Reading")
        st.markdown("- Grammar")
        st.page_link(
            "pages/3_High.py",
            label="고등학교 학습 시작하기",
            icon="📕",
            use_container_width=True
        )

st.divider()

st.markdown("## 📚 Learning Guide")

st.markdown("""
| 학습 영역 | 학습 내용 |
|---|---|
| Word Learning | 영어 단어, 한국어 뜻, 발음, 단어 퀴즈 |
| Reading | 장면별 지문 읽기, 전체 지문, 독해 퀴즈 |
| Grammar | 단계별 문법 설명, 예문, 문법 퀴즈 |
""")

st.info(
    "왼쪽 사이드바 또는 위의 학습 시작 버튼을 이용해 "
    "원하는 학교 단계를 선택하세요."
)

st.caption("English Learning Center | Greetings Around the World")
