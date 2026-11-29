import streamlit as st

from utils.charts import create_line_chart
from utils.calculations import (
    get_macro_overall,
    get_macro_summary
)

def render_global_macro(
    fed_rate,
    dxy_close,
    us10y,
    current_rate,
    rate_change,
    rate_trend,
    peak_rate,
    current_dxy,
    dxy_change,
    dxy_trend,
    peak_dxy,
    current_us10y,
    us10y_change,
    us10y_trend,
    peak_us10y,
):

    # OVERVIEW
    if "macro_selected" not in st.session_state:
        st.session_state.macro_selected = "Fed"

    macro_overall = get_macro_overall(
        rate_change,
        dxy_change,
        us10y_change
    )

    macro_summary = get_macro_summary(macro_overall)

    st.subheader("🌍 Global Macro Analysis")

    with st.container(border=True):
        st.markdown("### 🌐 Overall Outlook")
        st.success(macro_overall)

        st.markdown("### 📊 Key Indicators")

        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(border=True):
                st.markdown("#### 🏦 Fed Rate")
                st.markdown(f"## {current_rate:.2f}%")
                st.markdown(f"**{rate_trend}**")

                if st.button(
                    "Analyze",
                    key="fed_button",
                    use_container_width=True
                ):
                    st.session_state.macro_selected = "Fed"

        with col2:
            with st.container(border=True):
                st.markdown("#### 💵 US Dollar Index")
                st.markdown(f"## {current_dxy:.2f}")
                st.markdown(f"**{dxy_trend}**")

                if st.button(
                    "Analyze",
                    key="dxy_button",
                    use_container_width=True
                ):
                    st.session_state.macro_selected = "DXY"

        with col3:
            with st.container(border=True):
                st.markdown("#### 📜 US10Y Treasury")
                st.markdown(f"## {current_us10y:.2f}%")
                st.markdown(f"**{us10y_trend}**")

                if st.button(
                    "Analyze",
                    key="us10y_button",
                    use_container_width=True
                ):
                    st.session_state.macro_selected = "US10Y"

        st.markdown("### 📝 Summary")
        st.info(macro_summary)

    # DETAIL ANALYSIS
    selected_macro = st.session_state.macro_selected

    if selected_macro == "Fed":
        st.subheader("🏦 Fed Rate")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current Fed-Rate", f"{current_rate:.2f}%")

        with col2:
            st.metric("Peak Fed-Rate (10Y)", f"{peak_rate:.2f}%")

        with col3:
            st.metric("Last Change", f"{rate_change:.2f}%")

        with col4:
            st.metric("Trend", rate_trend)

        fig = create_line_chart(
            fed_rate,
            "Fed Rate",
            "Rate (%)"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.caption("Source: Federal Reserve Economic Data (FRED)")

    elif selected_macro == "DXY":
        st.subheader("💵 US Dollar Index")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current DXY", f"{current_dxy:.2f}")

        with col2:
            st.metric("Peak DXY (5Y)", f"{peak_dxy:.2f}")

        with col3:
            st.metric("Last Change", f"{dxy_change:.2f}")

        with col4:
            st.metric("Trend", dxy_trend)

        fig = create_line_chart(
            dxy_close,
            "DXY",
            "DXY Index"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.caption("Source: Yahoo Finance (yfinance)")

    else:
        st.subheader("📜 US10Y Treasury")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current US10Y", f"{current_us10y:.2f}%")

        with col2:
            st.metric("Peak US10Y (10Y)", f"{peak_us10y:.2f}%")

        with col3:
            st.metric("Last Change", f"{us10y_change:.2f}%")

        with col4:
            st.metric("Trend", us10y_trend)

        fig = create_line_chart(
            us10y,
            "US10Y",
            "US10Y Index"
        )

        st.plotly_chart(fig, use_container_width=True)
        st.caption("Source: Federal Reserve Economic Data (FRED)")

    st.divider()