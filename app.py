import streamlit as st

from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen
from src.screens.home_screen import home_screen
from src.components.dialog_auto_enroll import auto_enroll_dialog

def main():
    st.set_page_config(
        page_title="Snap Roll - Making Attendance Faster using AI",
        page_icon="https://file.aiquickdraw.com/imgcompressed/img/compressed_1750d896e5423e18d0a61bf0122e3bcc.webp",
       
    )
    if 'login_type' not in st.session_state:
        st.session_state['login_type'] = None


    if st.query_params.get('join-code') and st.session_state.login_type != 'student':
        st.session_state.login_type = 'student'


    match st.session_state['login_type']:
        case 'teacher':
            teacher_screen()

        case 'student':
            student_screen()

        case None:
            home_screen()

main()
