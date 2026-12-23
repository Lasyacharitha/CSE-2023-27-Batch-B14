import streamlit as st

PERSISTENT_DEFAULTS = {
    "crop_type": "Tomato",
    "quantity_kg": 500,
    "storage_type": "Ventilated",
    "packaging_type": "Plastic Crate",
}


def init_shared_state():
    """Ensure persistent crop/quantity/storage keys exist in session_state."""
    for key, val in PERSISTENT_DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = val


def sync_crop_from_widget():
    st.session_state["crop_type"] = st.session_state["widget_crop_type"]


def sync_qty_from_widget():
    st.session_state["quantity_kg"] = st.session_state["widget_quantity_kg"]
