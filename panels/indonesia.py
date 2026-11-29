import streamlit as st

def render_indonesia():
    # OVERVIEW
    # --------

    if "indonesia_selected" not in st.session_state:
        st.session_state.indonesia_selected = "BI Rate"

    with st.container(border=True):
        st.subheader("🇮🇩 Indonesia")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("### BI Rate")