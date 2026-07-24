import streamlit as st
import pandas as pd
import db_crud as db

def show_borrowers():
    st.header("Borrowers Directory")
    tab1, tab2, tab3, tab4 = st.tabs([":material/person: Borrowers List", ":material/add: Add New Borrower", ":material/edit: Edit Borrower", ":material/delete: Delete Borrower"])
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

    with tab3:
        st.subheader("Edit Borrower")
        borrowers=db.get_borrowers()
        if borrowers:
            options=[]
            for b in borrowers:
                options.append(str(b[0]) + " - " + b[2])

            selected=st.selectbox("Select Borrower *", options, key="edit_borrower_select")
            selected_id=int(selected.split(" - ")[0])

            current_borrower=None
            for b in borrowers:
                if b[0] == selected_id:
                    current_borrower=b
            
            with st.form("edit_borrower_form"):
                badge_id=st.text_input("Badge ID *", value=current_borrower[1])
                full_name=st.text_input("Full Name *", value=current_borrower[2])
                department=st.text_input("Department *", value=current_borrower[3])
                submit_button=st.form_submit_button("Edit Borrower")

            if submit_button:
                success, msg = db.update_borrower(selected_id, badge_id, full_name, department)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)
        else:
            st.info("No borrowers to edit.")

    with tab4:
        st.subheader("Delete Borrower")
        borrowers=db.get_borrowers()
        if borrowers:
            options=[]
            for b in borrowers:
                options.append(str(b[0]) + " - " + b[2])

            selected=st.selectbox("Select Borrower *", options, key="delete_borrower_select")
            selected_id=int(selected.split(" - ")[0])
        
            st.warning("This will permanently delete the borrower. This cannot be undone.")
            confirm=st.checkbox("Yes, I am sure I want to delete this borrower.")

            with st.form("delete_borrower_form", clear_on_submit=True):
                submit_button=st.form_submit_button("Delete Borrower")
            if submit_button:
                if not confirm:
                    st.error("Please check the confirmation box first.")
                else:
                    success, msg = db.delete_borrower(selected_id)
                    if success:
                        st.success(msg)
                    else:
                        st.error(msg)
        else:
            st.info("No borrowers to delete.")