# scan.py
import streamlit as st
import serial
import csv
import os
import time

PORT = "/dev/serial0"
BAUD = 9600

LIBRARY_FILE = "library.csv"
INVENTORY_FILE = "inventory.csv"

LIB_FIELDS = ["barcode", "name", "brand", "category"]
INV_FIELDS = ["barcode", "name", "brand", "category", "expiry date"]


# ---------- helpers ----------

def ensure_csv(path, fieldnames):
    if not os.path.exists(path):
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()


def load_library():
    ensure_csv(LIBRARY_FILE, LIB_FIELDS)
    with open(LIBRARY_FILE, "r", newline="") as f:
        return list(csv.DictReader(f))


def append_row(path, fieldnames, row):
    ensure_csv(path, fieldnames)
    with open(path, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writerow(row)


def start_scanner():
    try:
        ser = serial.Serial(PORT, BAUD, timeout=0)
        ser.reset_input_buffer()
        st.session_state.ser = ser
        st.session_state.buf = ""
        st.session_state.scanning = True
        st.session_state.status = f"Listening on {PORT} @ {BAUD}"
    except Exception as e:
        st.session_state.ser = None
        st.session_state.scanning = False
        st.session_state.status = f"Could not open port: {e}"


def stop_scanner():
    try:
        if st.session_state.get("ser"):
            st.session_state.ser.close()
    except Exception:
        pass
    st.session_state.ser = None
    st.session_state.scanning = False
    st.session_state.status = "Stopped."


# ---------- main UI ----------

def scanIntoInv():
    st.header("🔍 Scan into Inventory")

    defaults = {
        "ser": None,
        "scanning": False,
        "buf": "",
        "pending_code": "",
        "found_item": None,
        "status": "",
        "just_added": False,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    # --- top buttons ---
    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("▶️ Start scanning", use_container_width=True, disabled=st.session_state.scanning):
            start_scanner()

    with c2:
        if st.button("⏹ Stop scanning", use_container_width=True, disabled=not st.session_state.scanning):
            stop_scanner()

    with c3:
        if st.button("🏠 Home", use_container_width=True):
            stop_scanner()
            st.session_state.page = "home"
            st.rerun()

    if st.session_state.status:
        st.info(st.session_state.status)

    # ---------- HANDLE SCANNED BARCODE ----------
    if st.session_state.pending_code:
        code = st.session_state.pending_code
        st.subheader("Scanned barcode")
        st.code(code)

        if st.session_state.found_item:
            item = st.session_state.found_item
            st.success("Found in library")

            st.write({
                "name": item["name"],
                "brand": item["brand"],
                "category": item["category"],
            })

            with st.form("found_form"):
                expiry_date = st.date_input("Expiry date")
                submitted = st.form_submit_button("Add to inventory")

            if submitted:
                append_row(
                    INVENTORY_FILE,
                    INV_FIELDS,
                    {
                        "barcode": item["barcode"],
                        "name": item["name"],
                        "brand": item["brand"],
                        "category": item["category"],
                        "expiry date": expiry_date.strftime("%Y/%m/%d"),
                    },
                )

                st.session_state.pending_code = ""
                st.session_state.found_item = None
                st.session_state.just_added = True
                st.rerun()

        else:
            st.warning("Not found in library — add details")

            with st.form("notfound_form"):
                name = st.text_input("Name").strip().lower()
                brand = st.text_input("Brand").strip().lower()
                category = st.text_input("Category").strip().lower()
                expiry_date = st.date_input("Expiry date")
                submitted = st.form_submit_button("Save + add to inventory")

            if submitted:
                append_row(
                    LIBRARY_FILE,
                    LIB_FIELDS,
                    {
                        "barcode": code,
                        "name": name,
                        "brand": brand,
                        "category": category,
                    },
                )
                append_row(
                    INVENTORY_FILE,
                    INV_FIELDS,
                    {
                        "barcode": code,
                        "name": name,
                        "brand": brand,
                        "category": category,
                        "expiry date": expiry_date.strftime("%Y/%m/%d"),
                    },
                )

                st.session_state.pending_code = ""
                st.session_state.found_item = None
                st.session_state.just_added = True
                st.rerun()

        return  # prevent serial reading while form is open

    # ---------- STATUS ----------
    st.markdown("### Status")

    if st.session_state.just_added:
        st.success("Item added to inventory ✅ — Scan next item.")
        st.session_state.just_added = False
    elif st.session_state.scanning:
        st.write("Ready to scan.")
    else:
        st.write("Click **Start scanning**.")

    # ---------- SERIAL LOOP ----------
    if st.session_state.scanning and st.session_state.ser:
        try:
            data = st.session_state.ser.read(256)
            if data:
                st.session_state.buf += data.decode("ascii", errors="ignore")

                while "\r" in st.session_state.buf:
                    code, rest = st.session_state.buf.split("\r", 1)
                    st.session_state.buf = rest
                    code = code.strip()
                    if not code:
                        continue

                    found = None
                    for item in load_library():
                        if item.get("barcode", "").strip() == code:
                            found = item
                            break

                    st.session_state.pending_code = code
                    st.session_state.found_item = found
                    st.rerun()

        except Exception as e:
            st.error(f"Serial read error: {e}")
            stop_scanner()

        if st.session_state.scanning:
            time.sleep(0.1)
            st.rerun()


def show():
    scanIntoInv()
