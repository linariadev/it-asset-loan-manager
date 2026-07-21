import streamlit as st
import pandas as pd
import db_crud as db

def show_assets():
    st.header("Assets Inventory")
    assets = db.get_assets()
    if assets:
        table_data = []
        for a in assets:
            table_data.append({
                "Asset ID": a[0],
                "Tag Number": a[1],
                "Asset Name": a[2],
                "Asset Category": a[3],
                "Status": a[4]
            })
            
        df=pd.DataFrame(table_data)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No assets in the inventory.")