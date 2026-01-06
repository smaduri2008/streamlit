import streamlit as st

grades = ['A', 'B', 'C', 'D', 'F']

grade = st.selectbox(
    "What grade did you get?",
    grades
)

st.write("You got a:", grade)