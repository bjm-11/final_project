
# utils.py

import streamlit as st
import streamlit.components.v1 as components
import random

from content import (
    WORDS,
    READINGS,
    GRAMMAR,
    COMPREHENSION
)


def page_header(level):
    st.title(f"{level} English Learning")
    st.caption("Greetings Around the World")
    st.divider()


def word_learning(level):
    st.header("📚 Word Learning")
    words = WORDS[level]

    st.write(f"총 **{len(words)}개**의 단어를 학습합니다.")

    if "word_index_" + level not in st.session_state:
        st.session_state["word_index_" + level] = 0

    index_key = "word_index_" + level
    index = st.session_state[index_key]

    word, meaning = words[index]

    st.progress((index + 1) / len(words))

    st.markdown(f"### Word {index + 1} / {len(words)}")

    with st.container(border=True):
        st.markdown(
            f"<h1 style='text-align:center;'>{word}</h1>",
            unsafe_allow_html=True
        )

        components.html(
            f"""
            <div style="text-align:center; padding:10px;">
                <button onclick="speak()"
                style="padding:10px 20px; border-radius:10px;
                border:1px solid #cccccc; background:#f0f5ff;
                cursor:pointer; font-size:16px;">
                🔊 Listen to pronunciation
                </button>
            </div>
            <script>
            function speak() {{
                const utterance = new SpeechSynthesisUtterance(
                    {word!r}
                );
                utterance.lang = 'en-US';
                utterance.rate = 0.85;
                speechSynthesis.cancel();
                speechSynthesis.speak(utterance);
            }}
            </script>
            """,
            height=65
        )

        if st.button("뜻 확인하기", key=f"meaning_{level}_{index}",
                     use_container_width=True):
            st.session_state[f"show_meaning_{level}"] = True

        if st.session_state.get(f"show_meaning_{level}", False):
            st.success(f"뜻: {meaning}")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("⬅ 이전 단어", use_container_width=True,
                     disabled=(index == 0)):
            st.session_state[index_key] -= 1
            st.session_state[f"show_meaning_{level}"] = False
            st.rerun()

    with col2:
        if st.button("다음 단어 ➡", use_container_width=True,
                     disabled=(index == len(words) - 1)):
            st.session_state[index_key] += 1
            st.session_state[f"show_meaning_{level}"] = False
            st.rerun()

    if st.button("처음부터 다시 학습하기", use_container_width=True):
        st.session_state[index_key] = 0
        st.session_state[f"show_meaning_{level}"] = False
        st.rerun()

    st.divider()
    st.subheader("전체 단어 목록")

    with st.expander("단어와 뜻 한눈에 보기"):
        for i, (english, korean) in enumerate(words, 1):
            st.write(f"{i}. **{english}** — {korean}")


def word_quiz(level):
    st.header("✏️ Word Quiz")
    words = WORDS[level]

    st.write("영어 단어에 알맞은 한국어 뜻을 선택하세요.")

    count = len(words)

    if st.button("새로운 단어 퀴즈 시작", key=f"new_word_{level}"):
        shuffled = words.copy()
        random.shuffle(shuffled)
        st.session_state[f"word_quiz_{level}"] = shuffled[:10]
        st.session_state.pop(f"word_result_{level}", None)

    quiz_key = f"word_quiz_{level}"

    if quiz_key not in st.session_state:
        shuffled = words.copy()
        random.shuffle(shuffled)
        st.session_state[quiz_key] = shuffled[:10]

    questions = st.session_state[quiz_key]

    if f"word_result_{level}" in st.session_state:
        result = st.session_state[f"word_result_{level}"]

        st.subheader("퀴즈 결과")
        st.metric("점수", f"{result['score']} / {len(questions)}")

        for i, item in enumerate(result["details"], 1):
            word, correct, selected = item

            if selected == correct:
                st.success(f"{i}. {word} — 정답: {correct}")
            else:
                st.error(
                    f"{i}. {word} — 선택: {selected} / 정답: {correct}"
                )

        if st.button("다시 풀기", key=f"retry_word_{level}"):
            st.session_state.pop(f"word_result_{level}", None)
            st.rerun()

        return

    with st.form(f"word_form_{level}"):
        answers = []

        for i, (word, meaning) in enumerate(questions, 1):
            st.markdown(f"**Q{i}. {word}**")

            choices = [meaning]

            other_meanings = [
                m for w, m in words if w != word
            ]

            choices += random.Random(i + len(word)).sample(
                other_meanings,
                min(3, len(other_meanings))
            )

            random.Random(i * 17).shuffle(choices)

            answer = st.radio(
                "뜻을 선택하세요.",
                choices,
                key=f"word_answer_{level}_{i}",
                index=None
            )

            answers.append(answer)

            st.divider()

        submitted = st.form_submit_button(
            "채점하기",
            use_container_width=True
        )

    if submitted:
        if any(a is None for a in answers):
            st.warning("모든 문제에 답을 선택해주세요.")
        else:
            details = []
            score = 0

            for (word, correct), selected in zip(questions, answers):
                details.append((word, correct, selected))

                if selected == correct:
                    score += 1

            st.session_state[f"word_result_{level}"] = {
                "score": score,
                "details": details
            }
            st.rerun()


def reading_learning(level):
    st.header("📖 Reading")

    reading = READINGS[level]

    st.write("장면별로 지문을 읽고 내용을 이해해 보세요.")

    scenes = reading.split("\n\nScene ")

    for i, scene in enumerate(scenes):
        if i == 0:
            title = "Introduction"
            body = scene
        else:
            lines = scene.split("\n", 1)
            title = f"Scene {lines[0]}"
            body = lines[1] if len(lines) > 1 else ""

        with st.expander(title, expanded=(i == 0)):
            st.markdown(body)

    st.divider()

    st.subheader("전체 지문")
    with st.expander("전체 영어 지문 보기"):
        st.text(reading)


def reading_quiz(level):
    st.header("📝 Reading Comprehension")
    questions = COMPREHENSION[level]

    if f"reading_result_{level}" in st.session_state:
        result = st.session_state[f"reading_result_{level}"]

        st.subheader("퀴즈 결과")
        st.metric("점수", f"{result['score']} / {len(questions)}")

        for i, (question, choices, correct, selected) in enumerate(
            result["details"], 1
        ):
            if correct == selected:
                st.success(f"Q{i}. {question}\n\n정답: {correct}")
            else:
                st.error(
                    f"Q{i}. {question}\n\n"
                    f"선택: {selected}\n\n정답: {correct}"
                )

        if st.button("다시 풀기", key=f"retry_reading_{level}"):
            st.session_state.pop(f"reading_result_{level}", None)
            st.rerun()

        return

    with st.form(f"reading_form_{level}"):
        answers = []

        for i, (question, choices, correct) in enumerate(questions, 1):
            st.markdown(f"**Q{i}. {question}**")

            selected = st.radio(
                "정답을 선택하세요.",
                choices,
                index=None,
                key=f"reading_answer_{level}_{i}"
            )

            answers.append(selected)
            st.divider()

        submitted = st.form_submit_button(
            "채점하기",
            use_container_width=True
        )

    if submitted:
        if any(a is None for a in answers):
            st.warning("모든 문제에 답을 선택해주세요.")
        else:
            details = []
            score = 0

            for (question, choices, correct), selected in zip(
                questions, answers
            ):
                details.append((question, choices, correct, selected))

                if selected == correct:
                    score += 1

            st.session_state[f"reading_result_{level}"] = {
                "score": score,
                "details": details
            }
            st.rerun()


def grammar_learning(level):
    st.header("📘 Grammar Learning")

    grammar = GRAMMAR[level]

    for title, data in grammar.items():
        st.subheader(title)

        with st.container(border=True):
            st.markdown(data["설명"])

        st.divider()


def grammar_quiz(level):
    st.header("✍️ Grammar Practice")

    grammar = GRAMMAR[level]

    for title, data in grammar.items():
        st.subheader(title)

        quiz_id = (
            f"grammar_{level}_{title}"
        )

        if quiz_id in st.session_state:
            result = st.session_state[quiz_id]

            st.metric(
                "점수",
                f"{result['score']} / {len(data['문제'])}"
            )

            for i, (question, choices, correct, explanation, selected) in enumerate(
                result["details"], 1
            ):
                if correct == selected:
                    st.success(f"Q{i}. {question}\n\n정답: {correct}")
                else:
                    st.error(
                        f"Q{i}. {question}\n\n"
                        f"선택: {selected}\n\n정답: {correct}"
                    )

                st.info(f"해설: {explanation}")

            if st.button("다시 풀기", key=f"retry_{quiz_id}"):
                st.session_state.pop(quiz_id, None)
                st.rerun()

            st.divider()
            continue

        with st.form(f"form_{quiz_id}"):
            answers = []

            for i, (question, choices, correct, explanation) in enumerate(
                data["문제"], 1
            ):
                st.markdown(f"**Q{i}. {question}**")

                selected = st.radio(
                    "정답을 선택하세요.",
                    choices,
                    index=None,
                    key=f"{quiz_id}_{i}"
                )

                answers.append(selected)
                st.divider()

            submitted = st.form_submit_button(
                "채점하기",
                use_container_width=True
            )

        if submitted:
            if any(a is None for a in answers):
                st.warning("모든 문제에 답을 선택해주세요.")
            else:
                details = []
                score = 0

                for item, selected in zip(data["문제"], answers):
                    question, choices, correct, explanation = item

                    details.append(
                        (question, choices, correct, explanation, selected)
                    )

                    if selected == correct:
                        score += 1

                st.session_state[quiz_id] = {
                    "score": score,
                    "details": details
                }

                st.rerun()
