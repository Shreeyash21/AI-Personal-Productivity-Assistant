import streamlit as st
from database.db import Database

db = Database()

st.title("AI Productivity Assistant Dashboard")

tab1, tab2 = st.tabs(["Tasks", "Mood Tracker"])

with tab1:
    tasks = db.fetch_all("SELECT * FROM tasks")
    st.write("### Tasks")
    st.table(tasks)

with tab2:
    moods = db.fetch_all("SELECT * FROM moods")
    st.write("### Mood Tracker")
    st.table(moods)
