import streamlit as st

def style_background_home():
    st.markdown(
        """
        <style>
            .stApp {
                background-color: #5865F2 !important; #HOME SCREEN BACKGROUND COLOR
            }
            .stApp div[data-testid="stColumn"]{
                background-color:#E0E3FF!important;
                padding:2.5rem!important;
                border-radius: 5rem!important;
            
            }
        </style>
        """,
        unsafe_allow_html=True
    )

def style_background_dashboard():
    st.markdown(
        """

        <style>
            .stApp {
                
                background-color: #E0E3FF !important; #DASHBOARD SCREEN BACKGROUND COLOR
            }

            
            h1, h2, h3, h2 span, h3 span {
                color: #1F2233 !important;
            }
        </style>
        """,
        unsafe_allow_html=True
    )


def style_base_layout():
#  hide streamlits top bar and footer

    st.markdown("""
        <style>
        /*heading font*/
        @import url('https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Climate+Crisis:YEAR@1979&family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700&family=Montserrat:ital,wght@0,100..900;1,100..900&family=Outfit:wght@100..900&display=swap');

        /*body font*/
        @import url('https://fonts.googleapis.com/css2?family=Alfa+Slab+One&family=Climate+Crisis:YEAR@1979&family=Cormorant+Garamond:ital,wght@0,300..700;1,300..700&family=Montserrat:ital,wght@0,100..900;1,100..900&family=Outfit:wght@100..900&display=swap');

        /* hide top bar of streamlit */

          #Mainmenu, footer, header
            {visibility: hidden;
            }

            .block-container{
            padding-top:1.5 rem !important;
            }

            h1{
                font-family: 'Alfa Slab One',serif !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0rem !important;
                
            }
/* by default heading (snap class use h2 in streamlit) */
            h2 { 
                font-family: 'Alfa Slab One',serif !important;
                font-size: 2rem !important;               
                line-height: 0.9 !important;
                margin-bottom: 0rem !important;                 
            }

            h3,h4,p{
                font-family: 'Outfit',sans-serif !important;            
            }
            
            button{
                border-radius : 1.5rem !important;
                background-color :#5865F2 ! important;
                color: white !important;
                padding: 10px 20px !important;
                border :none !important;     
                transisition : transform 0.3s ease-in-out !important;
            }

            button[kind = "secondary"]{
                border-radius : 1.5rem !important;
                background-color :#EB459E ! important;
                color: white !important;
                padding: 10px 20px !important;
                border :none !important;
                transisition : transform 0.3s ease-in-out !important;
            }

            button[kind = "tertiary"]{
                border-radius : 1.5rem !important;
                background-color :black ! important;
                color: white !important;
                padding: 10px 20px !important;
                border :none !important;
                transisition : transform 0.3s ease-in-out !important;
            }

            button :hover{
                transform :scale(1.05)
}

    [data-testid="stWidgetLabel"] p {
        color: #1F2233 !important;
    }
        </style>
    """, unsafe_allow_html=True)

    
def dialog_style():
    st.markdown("""
    <style>
    [data-testid="stDialog"] *,
    [data-testid="stDialog"] [data-testid="stWidgetLabel"] p {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    </style>
    """, unsafe_allow_html=True)

def para_style(text):
    st.markdown(
        f'<div style="color: #1e293b;">{text}</div>',
        unsafe_allow_html= True
    )


def card_style():
    st.markdown("""<style>
    [role="dialog"], [role="dialog"] div
      {background-color: white !important;}
    [role="dialog"] h1, [role="dialog"] h2,
    [role="dialog"] h2 *, [role="dialog"] p,
    [role="dialog"] small {color: #111 !important;}
    [role="dialog"] button div
      {background-color: transparent !important;}
    [role="dialog"] button[kind="primary"] p
      {color: white !important;}
    [role="dialog"] [data-testid="stFileUploaderDropzone"]
      {background-color: #f0f2f6 !important;}
    </style>""", unsafe_allow_html=True)