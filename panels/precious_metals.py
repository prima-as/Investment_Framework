
import streamlit as st

from utils.charts import create_line_chart
from utils.calculations import (
    get_precious_overall,
    get_precious_summary
)

def render_precious_metals(
    gold_price,
    silver_price,
    current_gold,
    gold_change,
    gold_trend,
    peak_gold,
    current_silver,
    silver_change,
    silver_trend,
    peak_silver
):

    # OVERVIEW
    if "precious_selected" not in st.session_state:
        st.session_state.precious_selected = "Gold"

    precious_overall = get_precious_overall(
        gold_change,
        silver_change
    )

    precious_summary = get_precious_summary(
        precious_overall
    )

    st.subheader("🥇 Precious Metals")

    with st.container(border=True):
        st.markdown("### 🌐 Overall Outlook")
        st.success(precious_overall)

        st.markdown("### 📊 Key Indicators")

        col1, col2 = st.columns(2)

        with col1:
            with st.container(border=True):
                st.markdown("#### 🥇 Gold")
                st.markdown(f"## {current_gold:,.2f} USD/oz")
                st.markdown(f"**{gold_trend}**")

                if st.button(
                    "Analyze",
                    key="gold_button",
                    use_container_width=True
                ):
                    st.session_state.precious_selected = "Gold"

        with col2:
            with st.container(border=True):
                st.markdown("#### 🥈 Silver")
                st.markdown(f"## {current_silver:,.2f} USD/oz")
                st.markdown(f"**{silver_trend}**")

                if st.button(
                    "Analyze",
                    key="silver_button",
                    use_container_width=True
                ):
                    st.session_state.precious_selected = "Silver"

        st.markdown("### 📝 Summary")
        st.info(precious_summary)

    # DETAIL ANALYSIS
    selected_precious = st.session_state.precious_selected

    if selected_precious == "Gold":
        st.subheader("🥇 Gold")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current Gold (USD/oz)", f"{current_gold:,.2f}")

        with col2:
            st.metric("Peak Gold (5Y)-(USD/oz)", f"{peak_gold:,.2f}")

        with col3:
            st.metric("Last Change (USD/oz)", f"{gold_change:,.2f}")

        with col4:
            st.metric("Trend", gold_trend)

        fig = create_line_chart(
            gold_price,
            "Gold",
            "Price (USD/oz)"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.caption("Source: Yahoo Finance (yfinance)")

    else:
        st.subheader("🥈 Silver")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current Silver (USD/oz)", f"{current_silver:,.2f}")

        with col2:
            st.metric("Peak Silver (5Y)-(USD/oz)", f"{peak_silver:,.2f}")

        with col3:
            st.metric("Last Change (USD/oz)", f"{silver_change:,.2f}")

        with col4:
            st.metric("Trend", silver_trend)

        fig = create_line_chart(
            silver_price,
            "Silver",
            "Price (USD/oz)"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.caption("Source: Yahoo Finance (yfinance)")

    st.divider()