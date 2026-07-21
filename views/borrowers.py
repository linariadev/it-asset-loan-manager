import streamlit as st
import pandas as pd
import db_crud as db

def show_borrowers():
    st.header("Borrowers Directory")
    borrowers = db.get_borrowers()
    if borrowers:
        table_data = []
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