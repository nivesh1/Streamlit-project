import streamlit as st
st.title("My webapp")
agree = st.checkbox("I agree")
if agree:
    st.write("Great!")