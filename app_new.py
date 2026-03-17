import streamlit as st

from  datetime import datetime

st.set_page_config(layout="wide")

if "name" not in st.session_state:
    
    st.session_state.edit_name = False
    
_, top_right = st.columns([4,1])

with top_right:
    
     now = datetime.now().strftime("%d %b %Y<br>%H:%M:%S")
     st.markdown(
        
        f"<div style='text-align:right; font-size:16px;'>{now}</div">
        unsafe_allow_html=True
        
     )
        
if not st.session_state.name or st.session_state.edit_name:
    
    name_input = st.text_input("Please enter youre name", value=st.session_state.name)
    
    if name_input:
        st.session_state.name = name_input
        st.session_state.edit_name = False
        
   display_name = st.session_state.name if st.session_state.name else
   
   st.title (f"Welcome, {display_name} ")
   
   if st.session_state.name and not st.session_state.edit_name:
       
       col1, col2, col3 = st.columns([0.4, 0.2, 0.4])
       with col2:
           
           if st.button("Change Name"):
               
               
               st.session_state.edit_name = True
               
               
               
st.markdown("<br>", unsafe_allow_html=True)


st.markdown("How can I help you today?")


col_btn1, colbtn2, col_bt3 = st.columns(3)

with col_btn1:
    
    if st.button("📦 What's in fridge?"):
        
        st.success("Go to inventory")
        
        
with col_btn2:
    
    if st.button("🍳 Recipes")
    
    st.success("Go to recipe")
    
with col_btn3:
    
    if st.button("🔍 Scan Items")
    
    st.success("Scan your shopping")
    
    
