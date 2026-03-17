import streamlit as st
from inventory_logic import displaySorted
from recipe_generator import generate_recipe

def show():
    st.header("🍳 Cook")

    sorted_inventory = displaySorted()

    st.subheader("🗂 Ingredients Sorted by Expiry Date")

    for item in sorted_inventory:
        st.write(f"{item['name']} - Expires: {item['expiry date']}")

    if st.button("🍲 Generate Recipe Using Expiring Items"):
        with st.spinner("Generating recipe..."):
            recipe = generate_recipe(sorted_inventory)
        st.subheader("👨‍🍳 Suggested Recipe")
        st.write(recipe)

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun()