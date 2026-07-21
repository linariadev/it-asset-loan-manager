from email.mime import message

import streamlit as st
import pandas as pd
import db_crud as db

def show_loans():
    st.header("Loan & Return Desk")
    tab1, tab2 = st.tabs([
    ":material/north_east: Issue Loan",
    ":material/assignment_return: Return Asset"
    ])
    with tab1:
        st.subheader("Issue New Loan")
        available_assets=db.get_available_assets()
        borrowers=db.get_borrowers()
        if not available_assets:
            st.warning("No available assets to loan out right now.")
        elif not borrowers:
            st.warning("No borrowers found in the system.")
        else:
            asset_labels=[]
            for asset in available_assets:
                #asset[0]=asset_id, asset[1]=tag_number, asset[2]=name
                label= f"{asset[0]} - {asset[2]} ({asset[1]})"
                asset_labels.append(label)

            borrower_labels=[]
            for borrower in borrowers:
                #borrower[0]=borrower_id, borrower[1]=badge_id, borrower[2]=full_name
                label= f"{borrower[0]} - {borrower[2]} ({borrower[1]})"
                borrower_labels.append(label)
            with st.form("issue_form", clear_on_submit=True):
                selected_asset= st.selectbox("Select Available Asset *", asset_labels)
                selected_borrower= st.selectbox("Select Borrower *", borrower_labels)
                due_date= st.date_input("Due Date *")
                submit_button= st.form_submit_button("Issue Loan")
            if submit_button:
                asset_id= int(selected_asset.split(" - ")[0])
                borrower_id= int(selected_borrower.split(" - ")[0])
                success, msg = db.borrow_asset(asset_id, borrower_id, due_date)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)

    with tab2:
        st.subheader("Return Asset")
        loans=db.get_loans()
        active_loans=[]
    
        if loans:
            for loan in loans:
                return_date=loan[6]
                if return_date is None:
                    active_loans.append(loan)

        loans_labels=[]
        for loan in active_loans:
            #loan[0]=loan_id, loan[1]=asset_id, loan[2]=asset_name, loan[3]=borrower_name, loan[4]=borrow_date
            label= f"{loan[0]} - {loan[2]} borrowed by {loan[3]} on {loan[4]}"
            loans_labels.append(label)
        with st.form("return_form", clear_on_submit=True):
            selected_loan= st.selectbox("Select Active Loan *", loans_labels)
            submit_button= st.form_submit_button("Return Asset")
        
        if submit_button:
            loan_id= int(selected_loan.split(" - ")[0])
            success, msg = db.return_asset(loan_id)
            if success:
                st.success(msg)
            else:
                st.error(msg)
        