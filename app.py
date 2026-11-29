# ============================================================================================================
# region LIBRARIES
# ============================================================================================================

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# endregion
# ============================================================================================================
# region LOAD FUNCTIONS
# ============================================================================================================

from data_source import get_fred_rate
from data_source import get_dxy
from data_source import get_us10y
from data_source import get_pmi
from data_source import get_copper
from data_source import get_iron
from data_source import get_nickel
from data_source import get_gold
from data_source import get_oil
from data_source import get_silver
from data_source import get_natural_gas
from data_source import get_bi_rate

# endregion
# ============================================================================================================
# region STREAMLIT CONFIG
# ============================================================================================================

st.set_page_config(
    page_title="Investment Framework",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Top Down Investment Dashboard")
st.caption("Macro Indicators")
st.divider()

# endregion
# ============================================================================================================
# region HELPER FUNCTION
# ============================================================================================================

def get_trend(change):
    """Return trend text based on value change."""
    if change > 0:
        return "⬆️ Uptrend"
    elif change < 0:
        return "⬇️ Downtrend"
    else:
        return "↔️ Sideways"

def get_latest_metric(data):
    "Return Current Value, Previous Value, and Change"
    current = float(data.iloc[-1])
    previous = float(data.iloc[-2])
    change = current - previous
    return current, previous, change

def get_pmi_status(value):
    if value > 50:
        return "🟢 Expansion"
    elif value < 50:
        return "🔴 Contraction"
    else:
        return "🟡 Neutral"

def create_line_chart(data, title, yaxis_title):
    """
    Create standard plotly line chart.
    """
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=data.index,
            y=data,
            mode="lines",
            name=title
        )
    )

    fig.update_layout(
        template="plotly_dark",
        height=500,
        xaxis_title="Date",
        yaxis_title=yaxis_title,
        margin=dict(
            l=20,
            r=20,
            t=20,
            b=20
        )
    )

    return fig

def get_macro_overall(rate_change, dxy_change, us10y_change):
    """
    Return overall macro liquidity condition
    """
    score = 0
    if rate_change < 0:
        score += 1
    elif rate_change > 0:
        score -= 1

    if dxy_change < 0:
        score += 1
    elif dxy_change > 0:
        score -= 1

    if us10y_change < 0:
        score += 1
    elif us10y_change > 0:
        score -= 1

    if score >= 2: 
        return "🟢 Improving Liquidity"
    elif score <= -2:
        return "🔴 Tightening Liquidity"
    else:
        return "🟡 Mixed Signal"

def get_macro_summary(overall):
    """"
    Return macro summary based on overall condition
    """
    if overall == "🟢 Improving Liquidity":
        return (
            "Global liquidity condition is improving. Lower interest "
            "rates, a weeker USD, and declining Treasury yields "
            "generally create a more supportive environtment for risk assets and Emerging markets."
        )
    elif overall == "🔴 Tightening Liquidity":
        return (
            "Global liquidity condition is tightening. Higher interest "
            "rates, a stronger USD, and rising Treasury yields "
            "typically increase financial pressure and reduce investor's risk appetite."
            ""
        )
    else:
        return (
            "Macro indicators are sending mixed signals. Investors should "
            "wait for additional economic data before confirming the next market direction."
        )

def get_manufacturing_overall(china_pmi, us_pmi):
    """
    Return overall global manufacturing condition.
    """
    score = 0

    if china_pmi > 50:
        score += 1
    elif china_pmi < 50:
        score -= 1

    if us_pmi > 50:
        score += 1
    elif us_pmi < 50:
        score -= 1

    if score == 2:
        return "🟢 Global Expansion"
    elif score == -2:
        return "🔴 Global Contraction"
    else:
        return "🟡 Mixed Manufacturing"

def get_manufacturing_summary(overall):
    """
    Return manufacturing summary.
    """

    if overall == "🟢 Global Expansion":
        return (
            "Manufacturing activity remains in expansion across the world's "
            "largest economies. This suggests resilient industrial demand "
            "and supports the outlook for cyclical sectors."
        )

    elif overall == "🔴 Global Contraction":
        return (
            "Manufacturing activity is contracting across major economies. "
            "Weakening industrial demand may increase pressure on global "
            "growth and cyclical sectors."
        )

    else:
        return (
            "Manufacturing indicators are sending mixed signals. "
            "Investors should monitor future PMI releases to determine "
            "whether global manufacturing is strengthening or weakening."
        )

def get_industrial_overall(copper_change, iron_change, nickel_change):
    """
    Return overall industrial metals outlook.
    """

    score = 0

    if copper_change > 0:
        score += 1
    elif copper_change < 0:
        score -= 1

    if iron_change > 0:
        score += 1
    elif iron_change < 0:
        score -= 1

    if nickel_change > 0:
        score += 1
    elif nickel_change < 0:
        score -= 1

    if score >= 2:
        return "🟢 Strong Industrial Demand"

    elif score <= -2:
        return "🔴 Weak Industrial Demand"

    else:
        return "🟡 Mixed Industrial Demand"

def get_industrial_summary(overall):
    """
    Return industrial metals summary.
    """

    if overall == "🟢 Strong Industrial Demand":
        return (
            "Industrial metals continue to signal healthy global demand. "
            "Broad price strength across key metals suggests resilient "
            "manufacturing activity and ongoing infrastructure investment."
        )

    elif overall == "🔴 Weak Industrial Demand":
        return (
            "Industrial metals indicate weakening global demand. "
            "Broad price declines may reflect slowing manufacturing "
            "activity and softer investment in construction and industry."
        )

    else:
        return (
            "Industrial metals are sending mixed signals. "
            "Price movements are not yet aligned across key metals, "
            "suggesting that industrial demand remains uneven."
        )
def get_precious_overall(gold_change, silver_change):
    """
    Return overall precious metals outlook.
    """

    score = 0

    if gold_change > 0:
        score += 1
    elif gold_change < 0:
        score -= 1

    if silver_change > 0:
        score += 1
    elif silver_change < 0:
        score -= 1

    if score >= 2:
        return "🔴 Increasing Safe-Haven Demand"

    elif score <= -2:
        return "🟢 Decreasing Safe-Haven Demand"

    else:
        return "🟡 Mixed Safe-Haven Demand"

def get_precious_summary(overall):
    """
    Return precious metals summary.
    """

    if overall == "🔴 Increasing Safe-Haven Demand":
        return (
            "Precious metals are gaining strength, suggesting investors "
            "are increasing their allocation to safe-haven assets. This "
            "often reflects rising uncertainty and a more cautious market "
            "environment."
        )

    elif overall == "🟢 Decreasing Safe-Haven Demand":
        return (
            "Precious metals are weakening, indicating reduced demand for "
            "safe-haven assets. This generally reflects improving investor "
            "confidence and a stronger appetite for risk."
        )

    else:
        return (
            "Gold and silver are sending mixed signals. Investors appear "
            "to remain cautious while awaiting stronger market catalysts "
            "to determine the next direction."
        )

def get_energy_overall(oil_change, gas_change):
    """
    Return overall energy market outlook based on
    70% Oil and 30% Natural Gas.
    """

    score = 0

    # Oil (70%)
    if oil_change > 0:
        score += 0.7
    elif oil_change < 0:
        score -= 0.7

    # Natural Gas (30%)
    if gas_change > 0:
        score += 0.3
    elif gas_change < 0:
        score -= 0.3

    if score >= 0.5:
        return "🔴 Rising Inflation Pressure"

    elif score <= -0.5:
        return "🟢 Easing Inflation Pressure"

    else:
        return "🟡 Balanced Energy Market"

def get_energy_summary(overall):
    """
    Return energy market summary.
    """

    if overall == "🔴 Rising Inflation Pressure":
        return (
            "Energy prices are increasing, led primarily by crude oil. "
            "Higher energy prices may add inflationary pressure, increase "
            "business operating costs, and weigh on global economic growth."
        )

    elif overall == "🟢 Easing Inflation Pressure":
        return (
            "Energy prices are easing, helping reduce inflationary pressure "
            "and lowering input costs for businesses. This environment is "
            "generally supportive of economic growth and corporate margins."
        )

    else:
        return (
            "Energy markets are sending mixed signals. Oil and natural gas "
            "are moving in different directions, suggesting a balanced "
            "inflation outlook from the energy sector."
        )

# endregion
# ============================================================================================================
# region LOAD DATA
# ============================================================================================================

fed_rate = get_fred_rate()
dxy_close = get_dxy()
us10y = get_us10y()

china_pmi = get_pmi("China")
us_pmi = get_pmi("US")

copper_price = get_copper()
iron_price = get_iron()
nickel_price = get_nickel()

oil_price = get_oil()
gas_price = get_natural_gas()

gold_price = get_gold()
silver_price = get_silver()

bi_rate = get_bi_rate()
# endregion
# ============================================================================================================
# region CALCULATE METRICS
# ============================================================================================================

# Fed Rate
current_rate, previous_rate, rate_change = get_latest_metric(fed_rate)
peak_rate = fed_rate.max()
rate_trend = get_trend(rate_change)

# DXY
current_dxy, previous_dxy, dxy_change = get_latest_metric(dxy_close)
peak_dxy = dxy_close.max()
dxy_trend = get_trend(dxy_change)

# US10Y
current_us10y, previous_us10y, us10y_change = get_latest_metric(us10y)
peak_us10y = us10y.max()
us10y_trend = get_trend(us10y_change)

# PMI    
current_china_pmi, prev_china_pmi, china_pmi_change = get_latest_metric(china_pmi["Value"])
china_status = get_pmi_status(current_china_pmi)
current_us_pmi, prev_us_pmi, us_pmi_change = get_latest_metric(us_pmi["Value"])
us_status = get_pmi_status(current_us_pmi)

# Copper    
current_copper, prev_copper, copper_change = get_latest_metric(copper_price)
peak_copper = float(copper_price.max())
copper_trend = get_trend(copper_change)

# Iron    
current_iron, prev_iron, iron_change = get_latest_metric(iron_price["Value"])
peak_iron = float(iron_price["Value"].max())
iron_trend = get_trend(iron_change)

# Nickel    
current_nickel, prev_nickel, nickel_change = get_latest_metric(nickel_price["Value"])
peak_nickel = float(nickel_price["Value"].max())
nickel_trend = get_trend(nickel_change)

# Gold    
current_gold, prev_gold, gold_change = get_latest_metric(gold_price)
peak_gold = float(gold_price.max())
gold_trend = get_trend(gold_change)

# Silver    
current_silver, prev_silver, silver_change = get_latest_metric(silver_price)
peak_silver = float(silver_price.max()) 
silver_trend = get_trend(silver_change)

# Oil    
current_oil, prev_oil, oil_change = get_latest_metric(oil_price)
peak_oil = float(oil_price.max())
oil_trend = get_trend(oil_change)

# Gas    
current_gas, prev_gas, gas_change = get_latest_metric(gas_price)
peak_gas = float(gas_price.max())
gas_trend = get_trend(gas_change)

# BI Rate
current_bi_rate, prev_bi_rate, bi_rate_change = get_latest_metric(bi_rate)

# endregion
# ============================================================================================================
# region GLOBAL MACRO ANALYSIS
# ============================================================================================================

# OVERVIEW
# --------

if "macro_selected" not in st.session_state:
    st.session_state.macro_selected = "Fed"

macro_overall = get_macro_overall(
        rate_change,
        dxy_change,
        us10y_change
    )
macro_summary = get_macro_summary(
        macro_overall
    )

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

# DETAIL ANALYSIS GLOBAL MACRO
# ----------------------------

selected_macro = st.session_state.macro_selected
if selected_macro == "Fed":
        st.subheader("🏦 Fed Rate")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current Fed-Rate",
                f"{current_rate:.2f}%"
            )
        with col2:
            st.metric(
                "Peak Fed-Rate (10Y)",
                f"{peak_rate:.2f}%"
            )
        with col3:
            st.metric(
                "Last Change",
                f"{rate_change:.2f}%"
            )
        with col4:
            st.metric(
                "Trend",
                rate_trend
            )

        fig = create_line_chart(
                fed_rate,
                "Fed Rate",
                "Rate (%)"
            )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Federal Reserve Economic Data (FRED)")

elif selected_macro == "DXY":
        st.subheader("💵 US Dollar Index")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current DXY",
                f"{current_dxy:.2f}"
            )
        with col2:
            st.metric(
                "Peak DXY (5Y)",
                f"{peak_dxy:.2f}"
            )
        with col3:
            st.metric(
                "Last Change",
                f"{dxy_change:.2f}"
            )
        with col4:
            st.metric(
                "Trend",
                dxy_trend
            )

        fig = create_line_chart(
                dxy_close,
                "DXY",
                "DXY Index"
            )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Yahoo Finance (yfinance)")

else:
        st.subheader("📜 US10Y Treasury")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current US10Y",
                f"{current_us10y:.2f}%"
            )
        with col2:
            st.metric(
                "Peak US10Y (10Y)",
                f"{peak_us10y:.2f}%"
            )
        with col3:
            st.metric(
                "Last Change",
                f"{us10y_change:.2f}%"
            )
        with col4:
            st.metric(
                "Trend",
                us10y_trend
            )

        fig = create_line_chart(
                us10y,
                "US10Y",
                "US10Y Index"
            )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Federal Reserve Economic Data (FRED)")

st.divider()

# endregion
# ============================================================================================================
# region GLOBAL MANUFACTURING ANALYSIS
# ============================================================================================================

# OVERVIEW
# --------

if "manufacturing_selected" not in st.session_state:
    st.session_state.manufacturing_selected = "China PMI"

manufacturing_overall = get_manufacturing_overall(
        current_china_pmi,
        current_us_pmi,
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

# DETAIL ANALYSIS GLOBAL MANUFACTURING
# ------------------------------------

selected_manufacturing = st.session_state.manufacturing_selected
if selected_manufacturing == "China PMI":
        st.subheader("🇨🇳 China PMI")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current PMI",
                current_china_pmi
            )
        with col2:
            st.metric(
                "Previous PMI",
                prev_china_pmi
            )
        with col3:
            st.metric(
                "Monthly Change",
                f"{china_pmi_change:.2f}%"
            )
        with col4:
            st.metric(
                "Status",
                china_status
            )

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
            annotation_text="PMI = 50",
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: National Bureau of Statistics of China (NBS)")

else:
        st.subheader("🇺🇸 US PMI")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current PMI",
                current_us_pmi
            )
        with col2:
            st.metric(
                "Previous PMI",
                prev_us_pmi
            )
        with col3:
            st.metric(
                "Monthly Change",
                f"{us_pmi_change:.2f}%"
            )
        with col4:
            st.metric(
                "Status",
                us_status
            )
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
            annotation_text="PMI = 50",
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Institute for Supply Management (ISM)")

st.divider()

# endregion
# ============================================================================================================
# region INDUSTRIAL METALS ANALYSIS
# ============================================================================================================

# OVERVIEW
# --------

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

# DETAIL ANALYSIS INDUSTRIAL METALS
# ------------------------------------

selected_industrial = st.session_state.industrial_selected
if selected_industrial == "Copper":
        st.subheader("🟠 Copper")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current Copper (USD/lb)",
                f"{current_copper:,.2f}"
            )
        with col2:
            st.metric(
                "Peak Copper (5Y)-(USD/lb)",
                f"{peak_copper:,.2f}"
            )
        with col3:
            st.metric(
                "Last Change (USD/lb)",
                f"{copper_change:,.2f}"
            )
        with col4:
            st.metric(
                "Trend",
                copper_trend
            )

        fig = create_line_chart(
                copper_price,
                "Copper",
                "Price (USD/lb)"
            )
        
        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Yahoo Finance (yfinance)")

elif selected_industrial == "Iron":
        st.subheader("⚫ Iron Ore")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current Iron (USD/dmt)",
                f"{current_iron:,.2f}"
            )
        with col2:
            st.metric(
                "Peak Iron (5Y)-(USD/dmt)",
                f"{peak_iron:,.2f}"
            )
        with col3:
            st.metric(
                "Last Change (USD/dmt)",
                f"{iron_change:,.2f}"
            )
        with col4:
            st.metric(
                "Trend",
                iron_trend
            )

        fig = create_line_chart(
                iron_price["Value"],
                "Iron Ore",
                "Price (USD/dmt)"
            )
        
        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: macro_dataset.xlsx")

else:
        st.subheader("🟢 Nickel")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current Nickel (USD/MT)",
                f"{current_nickel:,.2f}"
           )
        with col2:
            st.metric(
                "Peak Nickel (5Y)-(USD/MT)",
                f"{peak_nickel:,.2f}"
           )
        with col3:
            st.metric(
                "Last Change (USD/MT)",
                f"{nickel_change:,.2f}"
           )
        with col4:
            st.metric(
                "Trend",
                nickel_trend
           )

        fig = create_line_chart(
                nickel_price["Value"],
                "Nickel",
                "Price (USD/MT)"
            )
        
        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: macro_dataset.xlsx")

st.divider()

# endregion
# ============================================================================================================
# region PRECIOUS METALS ANALYSIS
# ============================================================================================================

# OVERVIEW
# --------

if "precious_selected" not in st.session_state:
    st.session_state.precious_selected = "Gold"

precious_overall = get_precious_overall(
        gold_change,
        silver_change,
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

# DETAIL ANALYSIS PRECIOUS METALS
# ------------------------------------

selected_precious = st.session_state.precious_selected
if selected_precious == "Gold":
        st.subheader("🥇 Gold")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current Gold (USD/oz)",
                f"{current_gold:,.2f}"
            )
        with col2:
            st.metric(
                "Peak Gold (5Y)-(USD/oz)",
                f"{peak_gold:,.2f}"
            )
        with col3:
            st.metric(
                "Last Change (USD/oz)",
                f"{gold_change:,.2f}"
            )
        with col4:
            st.metric(
                "Trend",
                gold_trend
            )

        fig = create_line_chart(
                gold_price,
                "Gold",
                "Price (USD/oz)"
            )
        
        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Yahoo Finance (yfinance)")

else:
        st.subheader("🥈 Silver")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current Silver (USD/oz)",
                f"{current_silver:,.2f}"
            )
        with col2:
            st.metric(
                "Peak Silver (5Y)-(USD/oz)",
                f"{peak_silver:,.2f}"
            )
        with col3:
            st.metric(
                "Last Change (USD/oz)",
                f"{silver_change:,.2f}"
            )
        with col4:
            st.metric(
                "Trend",
                silver_trend
            )

        fig = create_line_chart(
                silver_price,
                "Silver",
                "Price (USD/oz)"
            )
        
        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Yahoo Finance (yfinance)")

# endregion
# ============================================================================================================
# region ENERGY ANALYSIS
# ============================================================================================================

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
                            use_container_width=True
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
                            use_container_width=True
                        ):
                        st.session_state.energy_selected = "Gas"

    st.markdown("### 📝 Summary")
    st.info(energy_summary)

# DETAIL ANALYSIS ENERGY
# ------------------------------------

selected_energy = st.session_state.energy_selected
if selected_energy == "Oil":
        st.subheader("🛢️ WTI Oil")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current Oil (USD/bbl)",
                f"{current_oil:,.2f}"
            )
        with col2:
            st.metric(
                "Peak Oil (5Y)-(USD/bbl)",
                f"{peak_oil:,.2f}"
            )
        with col3:
            st.metric(
                "Last Change (USD/bbl)",
                f"{oil_change:,.2f}"
            )
        with col4:
            st.metric(
                "Trend",
                oil_trend
            )

        fig = create_line_chart(
                oil_price,
                "WTI Oil",
                "Price (USD/bbl)"
            )
        
        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Yahoo Finance (yfinance)")

else:
        st.subheader("🔥 Natural Gas")

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric(
                "Current Natural Gas (USD/MMBtu)",
                f"{current_gas:,.2f}"
            )
        with col2:
            st.metric(
                "Peak Natural Gas (5Y)-(USD/MMBtu)",
                f"{peak_gas:,.2f}"
            )
        with col3:
            st.metric(
                "Last Change (USD/MMBtu)",
                f"{gas_change:,.2f}"
            )
        with col4:
            st.metric(
                "Trend",
                gas_trend
            )

        fig = create_line_chart(
                gas_price,
                "Natural Gas",
                "Price (USD/MMBtu)"
            )
        
        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.caption("Source: Yahoo Finance (yfinance)")

# endregion
# ============================================================================================================
# region INDONESIA
# ============================================================================================================

# OVERVIEW
# --------

if "indonesia_selected" not in st.session_state:
    st.session_state.indonesia_selected = "BI Rate"

with st.container(border=True):
    st.subheader("🇮🇩 Indonesia")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("### BI Rate")

# endregion