import streamlit as st
from src.quiz_agent import SportsQuizAgent

st.set_page_config(
    page_title="Sports Quiz Agent",
    page_icon="🏆",
)

st.title("🏆 Sports Quiz Agent")

st.write("Enter a sport or tournament to generate a quiz from recent sports news.")

topic = st.text_input("Enter a sport or topic", placeholder="e.g., Cricket, Football, Wimbledon")

if st.button("Generate Quiz"):
    if not topic.strip():
        st.warning("Please enter a topic.")
    else:
        with st.spinner("Generating quiz..."):
            try:
                agent = SportsQuizAgent()
                quiz = agent.generate(topic)
                st.success("Quiz generated successfully!")
                st.markdown(quiz)
            except Exception as e:
                st.error(f"An error occurred: {e}")