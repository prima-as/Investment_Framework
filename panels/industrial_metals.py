
import streamlit as st

from utils.charts import create_line_chart
from utils.calculations import (
    get_industrial_overall,
    get_industrial_summary
)

def render_industrial_metals(
    copper_price,
    iron_price,
    nickel_price,
    current_copper,
    copper_change,
    copper_trend,
    peak_copper,
    current_iron,
    iron_change,
    iron_trend,
    peak_iron,
    current_nickel,
    nickel_change,
    nickel_trend,
    peak_nickel
):

    # OVERVIEW
    if "industrial_selected" not in st.session_state:
        st.session_state.industrial_selected = "Copper"

    industrial_overall = get_industrial_overall(
        copper_change,
        iron_change,
        nickel_change
    )

    industrial_summary = get_industrial_summary(
        industrial_overall
    )

    st.subheader("🪨 Industrial Metals")

    with st.container(border=True):
        st.markdown("### 🌐 Overall Outlook")
        st.success(industrial_overall)

        st.markdown("### 📊 Key Indicators")

        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(border=True):
                st.markdown("#### 🟠 Copper")
                st.markdown(f"## {current_copper:,.2f} USD/lb")
                st.markdown(f"**{copper_trend}**")

                if st.button(
                    "Analyze",
                    key="copper_button",
                    use_container_width=True
                ):
                    st.session_state.industrial_selected = "Copper"

        with col2:
            with st.container(border=True):
                st.markdown("#### ⚫ Iron Ore")
                st.markdown(f"## {current_iron:,.2f} USD/dmt")
                st.markdown(f"**{iron_trend}**")

                if st.button(
                    "Analyze",
                    key="iron_button",
                    use_container_width=True
                ):
                    st.session_state.industrial_selected = "Iron"

        with col3:
            with st.container(border=True):
                st.markdown("#### 🟢 Nickel")
                st.markdown(f"## {current_nickel:,.2f} USD/MT")
                st.markdown(f"**{nickel_trend}**")

                if st.button(
                    "Analyze",
                    key="nickel_button",
                    use_container_width=True
                ):
                    st.session_state.industrial_selected = "Nickel"

        st.markdown("### 📝 Summary")
        st.info(industrial_summary)

    # DETAIL ANALYSIS
    selected_industrial = st.session_state.industrial_selected

    if selected_industrial == "Copper":
        st.subheader("🟠 Copper")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current Copper (USD/lb)", f"{current_copper:,.2f}")

        with col2:
            st.metric("Peak Copper (5Y)-(USD/lb)", f"{peak_copper:,.2f}")

        with col3:
            st.metric("Last Change (USD/lb)", f"{copper_change:,.2f}")

        with col4:
            st.metric("Trend", copper_trend)

        fig = create_line_chart(
            copper_price,
            "Copper",
            "Price (USD/lb)"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.caption("Source: Yahoo Finance (yfinance)")

    elif selected_industrial == "Iron":
        st.subheader("⚫ Iron Ore")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current Iron (USD/dmt)", f"{current_iron:,.2f}")

        with col2:
            st.metric("Peak Iron (5Y)-(USD/dmt)", f"{peak_iron:,.2f}")

        with col3:
            st.metric("Last Change (USD/dmt)", f"{iron_change:,.2f}")

        with col4:
            st.metric("Trend", iron_trend)

        fig = create_line_chart(
            iron_price["Value"],
            "Iron Ore",
            "Price (USD/dmt)"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.caption("Source: macro_dataset.xlsx")

    else:
        st.subheader("🟢 Nickel")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current Nickel (USD/MT)", f"{current_nickel:,.2f}")

        with col2:
            st.metric("Peak Nickel (5Y)-(USD/MT)", f"{peak_nickel:,.2f}")

        with col3:
            st.metric("Last Change (USD/MT)", f"{nickel_change:,.2f}")

        with col4:
            st.metric("Trend", nickel_trend)

        fig = create_line_chart(
            nickel_price["Value"],
            "Nickel",
            "Price (USD/MT)"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.caption("Source: macro_dataset.xlsx")

    st.divider()