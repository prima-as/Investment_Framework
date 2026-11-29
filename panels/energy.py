
import streamlit as st

from utils.charts import create_line_chart
from utils.calculations import (
    get_energy_overall,
    get_energy_summary,
)

def render_energy(
    oil_price,
    gas_price,
    current_oil,
    oil_change,
    oil_trend,
    peak_oil,
    current_gas,
    gas_change,
    gas_trend,
    peak_gas,
):
    # OVERVIEW
    # --------

    if "energy_selected" not in st.session_state:
        st.session_state.energy_selected = "Oil"

    energy_overall = get_energy_overall(
        oil_change,
        gas_change,
    )

    energy_summary = get_energy_summary(
        energy_overall
    )

    st.subheader("⚡️ Energy")

    with st.container(border=True):
        st.markdown("### 🌐 Overall Outlook")
        st.success(energy_overall)

        st.markdown("### 📊 Key Indicators")

        col1, col2 = st.columns(2)

        with col1:
            with st.container(border=True):
                st.markdown("#### 🛢️ WTI Oil")
                st.markdown(f"## {current_oil:,.2f} USD/bbl")
                st.markdown(f"**{oil_trend}**")

                if st.button(
                    "Analyze",
                    key="oil_button",
                    use_container_width=True,
                ):
                    st.session_state.energy_selected = "Oil"

        with col2:
            with st.container(border=True):
                st.markdown("#### 🔥 Natural Gas")
                st.markdown(f"## {current_gas:,.2f} USD/MMBtu")
                st.markdown(f"**{gas_trend}**")

                if st.button(
                    "Analyze",
                    key="gas_button",
                    use_container_width=True,
                ):
                    st.session_state.energy_selected = "Gas"

        st.markdown("### 📝 Summary")
        st.info(energy_summary)

    # DETAIL ANALYSIS ENERGY
    # ----------------------

    selected_energy = st.session_state.energy_selected

    if selected_energy == "Oil":
        st.subheader("🛢️ WTI Oil")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Current Oil (USD/bbl)",
                f"{current_oil:,.2f}",
            )

        with col2:
            st.metric(
                "Peak Oil (5Y)-(USD/bbl)",
                f"{peak_oil:,.2f}",
            )

        with col3:
            st.metric(
                "Last Change (USD/bbl)",
                f"{oil_change:,.2f}",
            )

        with col4:
            st.metric(
                "Trend",
                oil_trend,
            )

        fig = create_line_chart(
            oil_price,
            "WTI Oil",
            "Price (USD/bbl)",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

        st.caption("Source: Yahoo Finance (yfinance)")

    else:
        st.subheader("🔥 Natural Gas")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Current Natural Gas (USD/MMBtu)",
                f"{current_gas:,.2f}",
            )

        with col2:
            st.metric(
                "Peak Natural Gas (5Y)-(USD/MMBtu)",
                f"{peak_gas:,.2f}",
            )

        with col3:
            st.metric(
                "Last Change (USD/MMBtu)",
                f"{gas_change:,.2f}",
            )

        with col4:
            st.metric(
                "Trend",
                gas_trend,
            )

        fig = create_line_chart(
            gas_price,
            "Natural Gas",
            "Price (USD/MMBtu)",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

        st.caption("Source: Yahoo Finance (yfinance)")