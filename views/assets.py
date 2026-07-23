import streamlit as st
import pandas as pd
import db_crud as db

def show_assets():
    st.header("Assets Inventory")
    assets=db.get_assets()
    tab1, tab2, tab3, tab4 = st.tabs([":material/devices: Inventory List", ":material/add: Add New Asset", ":material/edit: Edit Asset", ":material/delete: Delete Asset"])
    with tab1:
        if assets:
            table_data=[]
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
    with tab2:
        st.subheader("Add New Asset")
        with st.form("add_asset_form", clear_on_submit=True):
            tag_number= st.text_input("Tag Number *")
            asset_name= st.text_input("Asset Name *")
            asset_category= st.text_input("Asset Category *")
            submit_button= st.form_submit_button("Add Asset")
        if submit_button:
            if not tag_number or not asset_name or not asset_category:
                st.error("Please fill in all required fields.")
            else:
                success, msg=db.add_asset(tag_number, asset_name, asset_category)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)
    
    with tab3:
        st.subheader("Edit Asset")
        assets = db.get_assets()
        if assets:
            options=[]
            for a in assets:
                options.append(str(a[0]) + " - " + a[2])

            selected=st.selectbox("Select Asset *", options, key="edit_select")
            selected_id=int(selected.split(" - ")[0])

            current_asset=None
            for a in assets:
                if a[0] == selected_id:
                    current_asset = a

            active_loan=db.get_active_loan_for_asset(selected_id)

            if active_loan:
                st.info("This asset is currently on loan. Status can only be changed by returning it in the Loans tab.")

            status=["Available", "Borrowed", "Maintenance", "Disposed"]
            
            with st.form("edit_asset_form"):
                tag_number=st.text_input("Tag Number *", value=current_asset[1])
                asset_name=st.text_input("Asset Name *", value=current_asset[2])
                asset_category=st.text_input("Asset Category *", value=current_asset[3])
                asset_status=st.selectbox(
                    "Status *", status,
                    index=status.index(current_asset[4]),
                    disabled=bool(active_loan)
                )
                submit_button=st.form_submit_button("Edit Asset")

            if submit_button:
                if active_loan:
                    success, msg = db.update_asset(selected_id, tag_number, asset_name, asset_category, current_asset[4])
                else:
                    success, msg = db.update_asset(selected_id, tag_number, asset_name, asset_category, asset_status)
                if success:
                    st.success(msg)
                else:
                    st.error(msg)
        else:
            st.info("No assets to edit.")

    with tab4:
        st.subheader("Delete Asset")
        assets=db.get_assets()

        if assets:
            options=[]
            for a in assets:
                options.append(str(a[0]) + " - " + a[2])

            selected=st.selectbox("Select Asset *", options, key="delete_select")
            selected_id=int(selected.split(" - ")[0])

            st.warning("This will permanently delete the asset. This cannot be undone.")
            confirm=st.checkbox("Yes, I am sure I want to delete this asset.")

            with st.form("delete_asset_form", clear_on_submit=True):
                submit_button=st.form_submit_button("Delete Asset")

            if submit_button:
                if not confirm:
                    st.error("Please check the confirmation box first.")
                else:
                    success, msg = db.delete_asset(selected_id)
                    if success:
                        st.success(msg)
                    else:
                        st.error(msg)
        else:
            st.info("No assets to delete.")