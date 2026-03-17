import streamlit as st
import csv
import pandas as pd

def sortExpiry(toSort):
    return sorted(toSort, key=lambda item: item["expiry date"])

def displaySorted():
    invlist = []
    try:
        with open("inventory.csv", "r") as inventory:
            reader = csv.DictReader(inventory)
            for row in reader:
                invlist.append(row)

        displaylist = sortExpiry(invlist)
        return displaylist

    except FileNotFoundError:
        return []

def deleteItem():
    inventory_list = displaySorted()

    if not inventory_list:
        st.warning("No items available to delete.")
        return

    df = pd.DataFrame(inventory_list)

    # Clean column names (important!)
    df.columns = df.columns.str.strip().str.lower()

    # Show inventory table
    st.dataframe(df, use_container_width=True)

    st.divider()
    st.subheader("🗑 Delete Items")

    # Create nice readable labels using your actual columns
    df["label"] = df.apply(
        lambda row: f'{row["name"]} ({row["brand"]}) - Exp: {row["expiry date"]}',
        axis=1
    )

    # Touch-friendly selector
    selected_labels = st.multiselect(
        "Select items to delete:",
        options=df["label"].tolist()
    )

    if selected_labels:
        st.write(f"{len(selected_labels)} item(s) selected.")

        if st.button("🗑 Delete Selected Items", use_container_width=True):

            # Remove selected rows
            df = df[~df["label"].isin(selected_labels)]

            # Drop helper column before saving
            df = df.drop(columns=["label"])

            df.to_csv("inventory.csv", index=False)

            st.success("Items deleted.")
            st.rerun()


def show():
    st.header("📦 Inventory")

    inventory_list = displaySorted()

    if inventory_list:
        st.subheader("Sorted by Expiry Date")

        st.subheader("Select items to delete")
        deleteItem()
        # Display nicely as a table instead of printing


    else:
        st.warning("No inventory found or inventory.csv is missing.")

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun()