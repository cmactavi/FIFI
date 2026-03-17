#All-UI-Subroutines.py

import streamlit as st
from  datetime import datetime

st.markdown("""
<style>
    /* Cover primary/secondary kinds */
    .stButton > button[kind="primary"],
    .stButton > button[kind="secondary"],
    .stButton > button {
        font-size: 3.8rem !important;
        padding: 1rem 2rem !important;
        border-radius: 12px !important;
        width: 100% !important;
        margin
    }
    /* Force inner text nodes regardless of DOM wrapper */
    .stButton > button span,
    .stButton > button p {
        font-size:1.8rem !important;
        line-height: 5.4 !important;
    }
</style>
""",unsafe_allow_html=True)

st.set_page_config(layout="wide")

st.markdown(
    """
    <style>
        [alt=Logo] {
            height: 7rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)
st.logo("image.png", size="large")

#session state

#if "name" not in st.session_state:
    
 #   st.session_state.name = ""
    
#if "edit_name" not in st.session_state:
    
 #   st.session_state.edit_name = False


#name input---------

#if not st.session_state.name or st.session_state.edit_name:
    
 #   name_input = st.text_input("Please enter your name", value=st.session_state.name)
    
  #  if name_input:
        
   #      st.session_state.name = name_input
        
    #     st.session_state.edit_name = False
    
        
#display_name = st.session_state.name if st.session_state.name else "user"

#st.title(f"Welcome, {display_name}")
    
#st.title(f"Welcome to FIFI")

import streamlit as st

st.markdown(
    "<h1 style='text-align: center;'>Welcome to Fifi</h1>",
    unsafe_allow_html=True
)



#st.logo("image.png", size="large")

#bottom_image = st.file_uploader('', type='jpg', key=6)
#if bottom_image is not None:
#    st.image(bottom_image, width=400) 


#if st.session_state.name and not st.session_state.edit_name:
    
#    col1, col2, col3 = st.columns([0.4, 0.2, 0.4])
    
 #   with col2:
        
  #      if st.button("Change Name"):
            
   #         st.session_state.edit_name = True
            
#st.markdown("<br>", unsafe_allow_html=True)
            

#if "name" not in st.session_state:
    
 #   st.session_state.edit_name = False
    
_, top_right = st.columns([4,1])

with top_right:
    
     now = datetime.now().strftime("%d %b %Y")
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
   # col1, col2, col3 = st.columns(3)
    col1 = st.columns(1)[0]

    with col1:
        if st.button("🔍 Scan", use_container_width=True):
            go("scan")

    with col1:
        if st.button("🍳 Cook", use_container_width=True):
            go("cook")

    with col1:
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
    
    

________________________________________________________-


#inventory.py
import streamlit as st

def show():
    st.header("🍳 Cook")

    st.write("Cooking logic / recipes go here.")

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun() 

_______________________________________________________

#scan.py
import streamlit as st
import serial
import csv
import os
import sys
import time
from datetime import datetime

PORT = "/dev/serial0"
BAUD = 9600

def show():
    st.header("🔍 Scan")

    st.write("Scanner interface will go here.")
    st.date_input("Best before date")


    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun()
        
        
____________________________


#cook.py

import streamlit as st

def show():
    st.header("🍳 Cook")

    st.write("Cooking logic / recipes go here.")

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun()









