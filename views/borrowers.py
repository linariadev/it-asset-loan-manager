import streamlit as st
import pandas as pd
import db_crud as db

def show_borrowers():
    st.header("Borrowers Directory")
    tab1, tab2 = st.tabs([":material/person: Borrowers List", ":material/add: Add New Borrower"])
    with tab1:
        borrowers=db.get_borrowers()
        if borrowers:
            table_data=[]
            for b in borrowers:
                table_data.append({
                    "Borrower ID": b[0],
                    "Badge ID": b[1],
                    "Full Name": b[2],
                    "Department": b[3]
                })
                
            df=pd.DataFrame(table_data)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No borrowers found in the directory.")
    with tab2:
        st.subheader("Add New Borrower")
        with st.form("add_borrower_form", clear_on_submit=True):
            badge_id= st.text_input("Badge ID *")
            full_name= st.text_input("Full Name *")
            department= st.text_input("Department *")
            submit_button= st.form_submit_button("Add Borrower")
        if submit_button:
            if not badge_id or not full_name or not department:
                st.error("Please fill in all required fields.")
            else:
                success, msg = db.add_borrower(badge_id, full_name, department)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)