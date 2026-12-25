import streamlit as st

from src.components.header import header_home
from src.components.footer import footer_home 
from src.ui.base_layout import style_background_home
from src.ui.base_layout import style_base_layout


def home_screen():

    style_background_home()
    header_home()
    style_base_layout()

    col1, col2 = st.columns(2, gap = "large")
    with col1:
        st.markdown("<h2 style = 'color : #000000; '> I'm a Student</h2>", unsafe_allow_html= True)
        st.image("https://i.pinimg.com/736x/6f/00/a6/6f00a67564a5669dcd7b81e4e51dbd14.jpg", width = 120)
        if st.button('Student Portal', type = 'primary',icon=':material/arrow_outward:', icon_position = 'right'):
            st.session_state['login_type'] = 'student'
            st.rerun()

    with col2:
        st.markdown("<h2 style = 'color : #000000; '> I'm a Teacher</h2>", unsafe_allow_html= True)
        st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTCDYYzSNuLx8CxUbcgWNQsVa0icOYBz3CVzg1WqKDYa19taHcBqqhvx7w&s=10", width = 120)
        if st.button('Teacher Portal', type = 'primary',icon=':material/arrow_outward:', icon_position = 'right'):
            st.session_state['login_type'] = 'teacher'
            st.rerun()
        

    st.space()
    
    footer_home()

