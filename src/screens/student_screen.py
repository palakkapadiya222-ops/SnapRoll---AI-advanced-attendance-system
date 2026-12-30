import streamlit as st
from src.ui.base_layout import style_background_dashboard
from src.components.header import header_dashboard
from src.ui.base_layout import style_base_layout
from src.components.footer import footer_dashboard 
from PIL import Image
import numpy as np
from src.pipeline.face_pipeline import predict_attendance, get_face_embedding, train_classifier
from src.database.db import get_all_students, create_student, get_student_subject, get_student_attendance, unenroll_student_to_subject
from src.pipeline.voice_pipeline import get_voice_embedding
import time
from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card
from src.components.dialog_auto_enroll import auto_enroll_dialog

from src.ui.base_layout import para_style

def student_dashboard():
    student_data = st.session_state.student_data
    student_id = student_data['student_id']
    c1,c2= st.columns(2, vertical_alignment = "center", gap = 'xxlarge')
    with c1:
        header_dashboard()
    with c2:
        st.subheader(f""" WELCOME {student_data['name']}""")
        if st.button("LOGOUT", type = 'secondary', key = 'loginbackbtn', shortcut="Ctrl+Backspace"):
            st.session_state['is_logged_in'] = False
            del st.session_state.student_data 
            st.rerun()
    
    st.space()

    c1, c2 = st.columns(2)
    with c1:
        st.header('your enrolled subjects')
    with c2:
        if st.button('Enrolled in subjects', type = 'primary', width = 'stretch'):
            enroll_dialog()

    st.divider()

    with st.spinner('Loading your enrolled subjects...'):
        subjects = get_student_subject(student_id)
        logs = get_student_attendance(student_id)

    stats_map = {}

    for log in logs:
        sid = log['subject_id']

        if sid not in stats_map:
            stats_map[sid] = {"total": 0 ,"attended" : 0}

        stats_map[sid]['total'] += 1

        if log.get('is_present'):
            stats_map[sid]['attended'] += 1

    cols = st.columns(2)
    for i ,sub_node in enumerate(subjects):
        sub = sub_node['subjects']
        sid = sub['subject_id']

        stats = stats_map.get(sid,{"total":0,"attended":0})

        def unenroll_button():
                if st.button("unenroll from this course", type = "tertiary", width= 'stretch', icon = ':material/delete_forever:',key = f"unenroll{'sid'}_from_{sub['name']}"):
                    unenroll_student_to_subject(student_id,sid)
    

        with cols[i % 2]:
            subject_card(
                name = sub['name'],
                code = sub['subject_code'],
                section = sub['section'],
                stats = [
                    ('📅', 'Total',stats['total']),
                    ('✅', 'Attended',stats['attended'])
                ],
                footer_callback= unenroll_button

            )
    footer_dashboard()

def go_home():
    st.session_state["login_type"] = None

def student_screen():
    style_background_dashboard()
    style_base_layout()

    if "student_data" in st.session_state:
        join_code = st.query_params.get('join-code')
        if join_code:
            auto_enroll_dialog(join_code)
        student_dashboard()
        return


    show_registration = False
     
    c1,c2= st.columns(2, vertical_alignment = "center", gap = 'xxlarge')
    with c1:
        header_dashboard()
    with c2:

        if st.button("GO BACK TO HOME", type = 'secondary', key = 'registerbackbtn', shortcut="Ctrl+Backspace", on_click=go_home):
            st.session_state['Login_type'] = None
            st.rerun()

    st.space()
    st.space()
    st.markdown("<h2 style = 'color : #000000;text-align : center; '> Login Using Face ID </h2>", unsafe_allow_html= True)
    st.space()
    taken_photo = st.camera_input("Position Your Face in The Center")

    if taken_photo:
        img = np.array(Image.open(taken_photo))

        with st.spinner ('AI is Scanning...'):
            detected, all_ids, num_faces = predict_attendance(img)

            if num_faces == 0:
                st.warning('Face Not Found')
            else:
                if detected:
                    student_id = list(detected.keys())[0] 
                    all_students = get_all_students()
                    student = next((s for s in all_students if s ['student_id'] == student_id), None)

                    if student :
                        
                        st.session_state.is_logged_in = True
                        st.session_state.user_role = 'student'
                        st.session_state.student_data = student
                        st.toast(f'Welcome Back {student['name']}')
                        time.sleep(1)
                        st.rerun()

                else:
                    st.info('Face not recognized! You might be a new student !')
                    show_registration = True

    if show_registration:
        with st.container(border = True):
            st.header('register new profile')
            new_name = st.text_input("Enter your name", placeholder= 'Enter your name' )

            st.subheader('Optional : Voice Enrollment')
            st.info("Enroll your for only attendance")

            audio_data = None

            try:
                audio_data = st.audio_input('Record a short phase like I am present, My namee is Akash.')
            except Exception :
                st.error('Audio Data Failed')

            if st.button('Create Account', type = 'primary'):
                if new_name :
                    with st.spinner('Create profile..'):
                        img = np.array(Image.open(taken_photo))
                        encoding = get_face_embedding(img)

                        if encoding:
                            face_emb = encoding[0].tolist()

                            voice_emb = None 
                            if audio_data:
                                voice_emb = get_voice_embedding(audio_data.read())

                            response_data = create_student(new_name , face_embedding = face_emb, voice_embedding = voice_emb)

                            if response_data:
                                train_classifier()
                               
                                st.session_state.is_logged_in = True
                                st.session_state.user_role = 'student'
                                st.session_state.student_data = response_data[0]
                                st.toast(f'Profile created ! Hii {new_name} !')
                                time.sleep(1)
                                st.rerun()

                        else:
                            st.error('Coudnt Capture your facial features for registration')        

                else:
                    st.warning ('Please enter your name ')



    footer_dashboard()
    