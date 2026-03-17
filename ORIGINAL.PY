import streamlit as st

st.set_page_config(
    page_title="FiFi",
    page_icon="🍳",
    layout="wide"
)

st.title("FIFI")
st.subheader("What would you like to do?")

# Simple page routing using session state
if "page" not in st.session_state:
    st.session_state.page = "home"


def go(page):
    st.session_state.page = page
    st.rerun()


if st.session_state.page == "home":
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🔍 Scan", use_container_width=True):
            go("scan")

    with col2:
        if st.button("🍳 Cook", use_container_width=True):
            go("cook")

    with col3:
        if st.button("📦 Inventory", use_container_width=True):
            go("inventory")

elif st.session_state.page == "scan":
    import scan
    scan.show()

elif st.session_state.page == "cook":
    import cook
    cook.show()

elif st.session_state.page == "inventory":
    import inventory
    inventory.show()
    



