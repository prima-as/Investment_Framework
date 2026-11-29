
import streamlit as st
import plotly.graph_objects as go

from utils.calculations import (
    get_manufacturing_overall,
    get_manufacturing_summary
)

def render_manufacturing(
    china_pmi,
    us_pmi,
    current_china_pmi,
    prev_china_pmi,
    china_pmi_change,
    china_status,
    current_us_pmi,
    prev_us_pmi,
    us_pmi_change,
    us_status
):

    # OVERVIEW
    if "manufacturing_selected" not in st.session_state:
        st.session_state.manufacturing_selected = "China PMI"

    manufacturing_overall = get_manufacturing_overall(
        current_china_pmi,
        current_us_pmi
    )

    manufacturing_summary = get_manufacturing_summary(
        manufacturing_overall
    )

    st.subheader("🏭 Global Manufacturing Overview")

    with st.container(border=True):
        st.markdown("### 🌐 Overall Outlook")
        st.success(manufacturing_overall)

        st.markdown("### 📊 Key Indicators")

        col1, col2 = st.columns(2)

        with col1:
            with st.container(border=True):
                st.markdown("#### 🇨🇳 China PMI")
                st.markdown(f"## {current_china_pmi:.1f}%")
                st.markdown(f"**{china_status}**")

                if st.button(
                    "Analyze",
                    key="china_button",
                    use_container_width=True
                ):
                    st.session_state.manufacturing_selected = "China PMI"

        with col2:
            with st.container(border=True):
                st.markdown("#### 🇺🇸 US PMI")
                st.markdown(f"## {current_us_pmi:.1f}")
                st.markdown(f"**{us_status}**")

                if st.button(
                    "Analyze",
                    key="us_button",
                    use_container_width=True
                ):
                    st.session_state.manufacturing_selected = "US PMI"

        st.markdown("### 📝 Summary")
        st.info(manufacturing_summary)

    # DETAIL ANALYSIS
    selected_manufacturing = st.session_state.manufacturing_selected

    if selected_manufacturing == "China PMI":
        st.subheader("🇨🇳 China PMI")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current PMI", current_china_pmi)

        with col2:
            st.metric("Previous PMI", prev_china_pmi)

        with col3:
            st.metric("Monthly Change", f"{china_pmi_change:.2f}%")

        with col4:
            st.metric("Status", china_status)

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=china_pmi["Date"],
                y=china_pmi["Value"],
                mode="lines",
                name="China PMI"
            )
        )

        fig.update_layout(
            height=500,
            template="plotly_dark",
            xaxis_title="Date",
            yaxis_title="PMI Value",
            margin=dict(
                l=20,
                r=20,
                t=20,
                b=20
            )
        )

        fig.update_xaxes(
            dtick="M1",
            tickformat="%b %Y",
            tickangle=0
        )

        fig.add_hline(
            y=50,
            line_dash="dash",
            line_color="yellow",
            annotation_text="PMI = 50"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption("Source: National Bureau of Statistics of China (NBS)")

    else:
        st.subheader("🇺🇸 US PMI")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Current PMI", current_us_pmi)

        with col2:
            st.metric("Previous PMI", prev_us_pmi)

        with col3:
            st.metric("Monthly Change", f"{us_pmi_change:.2f}%")

        with col4:
            st.metric("Status", us_status)

        fig = go.Figure()

        fig.add_trace(
            go.Scatter(
                x=us_pmi["Date"],
                y=us_pmi["Value"],
                mode="lines",
                name="US PMI"
            )
        )

        fig.update_layout(
            height=500,
            template="plotly_dark",
            xaxis_title="Date",
            yaxis_title="PMI Value",
            margin=dict(
                l=20,
                r=20,
                t=20,
                b=20
            )
        )

        fig.update_xaxes(
            dtick="M1",
            tickformat="%b %Y",
            tickangle=0
        )

        fig.add_hline(
            y=50,
            line_dash="dash",
            line_color="yellow",
            annotation_text="PMI = 50"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.caption("Source: Institute for Supply Management (ISM)")

    st.divider()