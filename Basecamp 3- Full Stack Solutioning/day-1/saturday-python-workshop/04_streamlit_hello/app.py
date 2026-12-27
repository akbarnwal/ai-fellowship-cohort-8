import streamlit as st

st.set_page_config(page_title="My First Streamlit App", page_icon="👋")
st.title("My First Streamlit Application")
st.write("Welcome to rapid UI prototyping with Python.")

name = st.text_input("Enter your name")

if st.button("Greet me"):
    if name.strip():
        st.success(f"Hello, {name}!")
    else:
        st.warning("Please enter your name.")