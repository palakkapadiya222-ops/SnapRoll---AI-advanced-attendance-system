import streamlit as st

def footer_home():
    st.markdown("""
        <div style = "margin-top = 2rem; display = flex; gap:6px;justify-content: centre;items-align:center">
        <p style = "font-weight:bold; color:white;">Created by <strong>PALAK KAPADIYA</strong> </p>
        

    """,
    unsafe_allow_html = True)


def footer_dashboard():
    st.markdown("""
        <div style = "margin-top = 2rem; display = flex; gap:6px;justify-content: centre;items-align:center">
        <p style = "font-weight:bold; color:black ;">Created by <strong>PALAK KAPADIYA</strong> </p>
        
        </div>

    """,
    unsafe_allow_html = True)