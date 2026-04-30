import streamlit as st
import requests

st.title("ZeroLeak AI")

task = st.text_area("Enter task")

if st.button("Run"):
    res = requests.post("http://localhost:8000/run", json={"task": task})
    st.write(res.json())