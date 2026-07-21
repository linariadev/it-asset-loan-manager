import streamlit as st
import pandas as pd
from datetime import date  
import db_crud as db

def show_dashboard():
    st.header("Dashboard Overview")
    
    today=date.today().strftime("%Y-%m-%d")
    
    assets=db.get_assets()
    available_assets=db.get_available_assets()
    loans=db.get_loans()
    
    active_loans=[]
    overdue_loans=[]
    
    if loans:
        for loan in loans:
            due_date=loan[5]
            return_date=loan[6]
            
            if return_date is None:
                active_loans.append(loan)
                if due_date and due_date < today:
                    overdue_loans.append(loan)

    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Assets", len(assets) if assets else 0)
    col2.metric("Available Assets", len(available_assets) if available_assets else 0)
    col3.metric("Active Loans", len(active_loans))
    col4.metric("Overdue Loans", len(overdue_loans))

    st.markdown("---")

    
    if overdue_loans:
        st.error(f":material/warning: Attention: You have {len(overdue_loans)} overdue loan(s)!")

    
    st.subheader("Current Active Loans")
    if active_loans:
        table_data=[]
        for loan in active_loans:
            table_data.append({
                "Loan ID": loan[0],
                "Tag Number": loan[1],
                "Asset Name": loan[2],
                "Borrower Name": loan[3],
                "Borrow Date": loan[4],
                "Due Date": loan[5]
            })
            
        df=pd.DataFrame(table_data)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No active loans at the moment.")