import streamlit as st
from  datetime import datetime

st.set_page_config(
    page_title="Welcome, user",
    page_icon="🍳",
    layout="wide"
)


#session state

if "name" not in st.session:
    
    st.session_state.name = ""
    
if "edit_name" not in st.session_state:
    
    st.session_state.edit_name = False
    
    
    
#name input---------

if not st.session_state.name or st.session_state.edit_name:
    
    name_input = st.text_input("Please enter your name", value=st.session_state.name)
    
    if name_input:
        
         st.session_state.name = name_input
        
         st.session_state.edit_name = False
    
        
display_name = st.session_state.name if st.session_state.name else "user"

st.title(f"Welcome, {display_name}")

if st.session_state.name and not st.session_state.edit_name:
    
    col1, col2, col3 = st.columns([0.4, 0.2, 0.4])
    
    with col2:
        
        if st.button("Change Name"):
            
            st.session_state.edit_name = True
            
st.markdown("<br>", unsafe_allow_html=True)
            

if "name" not in st.session_state:
    
    st.session_state.edit_name = False
    
_, top_right = st.columns([4,1])

with top_right:
    
     now = datetime.now().strftime("%d %b %Y<br>%H:%M:%S")
     st.markdown(
        
        f"<div style='text-align:right; font-size:16px;'>{now}</div>"
        ,
    
        unsafe_allow_html=True
        
     )


st.subheader("How can I help you today?")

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
    





