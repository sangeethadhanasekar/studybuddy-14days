import streamlit as st
from llm import get_llm
from chat import chat_window_func
from chains import study_chain_func, make_flashcards

llm = get_llm()
st.sidebar.title("OPTIONS")
category = st.sidebar.selectbox("Choose Category", ["Chat","Explain","Flashcard"])

if category in ("Chat"):
    st.title("StudyBuddy - 'Chat' mode")
    chat_window_func(st)
if category in ("Explain"):
    st.session_state.messages=[]
    st.title("Studybuddy - 'Explain' mode")  
    study_chain_func(st)
if category in ("Flashcard"):
    st.session_state.messages=[]
    st.title("Studybuddy - 'Flashcard' mode")
    topic = st.text_input("Enter the topic to create flashcards")
    make_flashcards(topic)

