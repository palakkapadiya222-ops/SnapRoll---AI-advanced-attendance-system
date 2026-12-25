import streamlit as st

def header_home():
    
    st.markdown("""
        <div style = "display: flex-direction: column; align-items: center; justify-content: center; margin-bottom :30px; margin-top:30px">
            <img src= "https://file.aiquickdraw.com/imgcompressed/img/compressed_1750d896e5423e18d0a61bf0122e3bcc.webp", style = 'height :200px'/>
            <h1 style = 'text-align: center; color: #E0E3FF; font-family: "Alfa Slab One",serif; font-size: 3.5rem; line-height: 1.1; margin-bottom: 0rem;'> SNAP ROLL </h1>
                        
        </div>

    """, unsafe_allow_html=True)

def header_dashboard():
    
    st.markdown("""
        <div style = 'display: flex; align-items: center; justify-content: center;gap : 10px'>
            <img src = "https://file.aiquickdraw.com/imgcompressed/img/compressed_1750d896e5423e18d0a61bf0122e3bcc.webp", style = 'height :90px'/>
            <h2><span style = 'text-align: left; color: #9933ff!important;'> SNAP ROLL </span></h2>

        </div>

    """, unsafe_allow_html=True)