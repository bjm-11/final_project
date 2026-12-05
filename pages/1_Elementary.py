
# pages/1_Elementary.py

import streamlit as st
from utils import (
    page_header,
    word_learning,
    word_quiz,
    reading_learning,
    reading_quiz,
    grammar_learning,
    grammar_quiz
)

st.set_page_config(
    page_title="Elementary English",
    page_icon="🐣",
    layout="wide"
)

level = "초등학교"

page_header(level)

menu = st.sidebar.radio(
    "Elementary Learning Menu",
    [
        "Word Learning",
        "Word Quiz",
        "Reading",
        "Reading Quiz",
        "Grammar Learning",
        "Grammar Quiz"
    ]
)

if menu == "Word Learning":
    word_learning(level)

elif menu == "Word Quiz":
    word_quiz(level)

elif menu == "Reading":
    reading_learning(level)

elif menu == "Reading Quiz":
    reading_quiz(level)

elif menu == "Grammar Learning":
    grammar_learning(level)

elif menu == "Grammar Quiz":
    grammar_quiz(level)

st.sidebar.divider()
st.sidebar.caption("Elementary School")
