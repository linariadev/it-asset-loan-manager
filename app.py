import streamlit as st
import pandas as pd
import db_crud as db
from streamlit_option_menu import option_menu

from views.dashboard import show_dashboard
from views.assets import show_assets
from views.borrowers import show_borrowers
from views.loans import show_loans

st.set_page_config(page_title="Yazaki IT Asset Manager", page_icon="static\logo2.png", layout='wide', initial_sidebar_state="expanded")

st.markdown("""
<style>
/* remove rounding from sidebar img */
[data-testid="stSidebar"] img {
    border-radius: 0 !important;
}
            
h2 {
    color: #002B49 !important;
    font-size: 26px !important;
    font-weight: 600 !important;
    padding-bottom: 8px !important;
    border-bottom: 2px solid #e9ecef !important;
    margin-bottom: 20px !important;
}
            
</style>
""", unsafe_allow_html=True)

st.sidebar.image("static/logo1.png", use_container_width=True)

st.title("Yazaki IT Asset Manager")

with st.sidebar:
    choice = option_menu(
        menu_title=None,
        options=["Dashboard", "Assets Inventory", "Borrowers", "Loan & Return"],
        icons=["speedometer2", "laptop", "people", "arrow-left-right"], 
        default_index=0,
        styles={
            "container": {"padding": "5px!", "background-color": "#f8f9fa"},
            "icon": {"color": "#e74c3c", "font-size": "18px"}, 
            "nav-link": {"font-size": "14px", "text-align": "left", "margin": "2px"},
            "nav-link-selected": {"background-color": "#2c3e50", "color": "white"},
        }
    )


if choice == "Dashboard":
    show_dashboard()

elif choice == "Assets Inventory":
    show_assets()
    

elif choice == "Borrowers":
    show_borrowers()
    

elif choice == "Loan & Return":
    show_loans()