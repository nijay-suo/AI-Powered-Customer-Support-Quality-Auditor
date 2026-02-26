import streamlit as st
import os
from modules.transcriber import transcribe_audio
from modules.analyzer import analyze_transcript
from modules.evaluate import extract_scores, calculate_final_score

st.set_page_config(page_title="Call QA Evaluator", layout="wide")

st.title("Call Quality Evaluation Dashboard")

uploaded_file = st.file_uploader("Upload Audio File", type=["wav", "mp3", "m4a"])

if uploaded_file:

    temp_path = os.path.join("audio", uploaded_file.name)

    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.info("Transcribing audio...")
    transcript = transcribe_audio(temp_path)

    st.info("Running LLM evaluation...")
    analysis = analyze_transcript(transcript)

    scores = extract_scores(analysis)
    final_score = calculate_final_score(scores)

    st.subheader("Score Breakdown")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Empathy", f"{scores['empathy']}/10")
        st.progress(scores['empathy'] / 10)

        st.metric("Compliance", f"{scores['compliance']}/10")
        st.progress(scores['compliance'] / 10)

        st.metric("Resolution", f"{scores['resolution']}/10")
        st.progress(scores['resolution'] / 10)

    with col2:
        st.metric("Professionalism", f"{scores['professionalism']}/10")
        st.progress(scores['professionalism'] / 10)

        st.metric("Communication", f"{scores['communication']}/10")
        st.progress(scores['communication'] / 10)

        st.metric("Final Score", f"{final_score}/100")
        st.progress(final_score / 100)

    st.subheader("Transcript")
    st.write(transcript)

    st.subheader("Full Analysis")
    st.write(analysis)