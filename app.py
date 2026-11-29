# region IMPORT LIBRARIES
# ============================================================================================================

import streamlit as st

# Data Sources
from data_source import (
    get_fred_rate,
    get_dxy,
    get_us10y,
    get_pmi,
    get_copper,
    get_iron,
    get_nickel,
    get_gold,
    get_oil,
    get_silver,
    get_natural_gas,
    get_bi_rate,
)

# Calculations
from utils.calculations import (
    get_trend,
    get_latest_metric,
    get_pmi_status,
)

# Dashboard Panels
from panels.global_macro import render_global_macro
from panels.manufacturing import render_manufacturing
from panels.industrial_metals import render_industrial_metals
from panels.precious_metals import render_precious_metals
from panels.energy import render_energy
from panels.indonesia import render_indonesia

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
current_rate, _, rate_change = get_latest_metric(fed_rate)
peak_rate = fed_rate.max()
rate_trend = get_trend(rate_change)

# DXY
current_dxy, _, dxy_change = get_latest_metric(dxy_close)
peak_dxy = dxy_close.max()
dxy_trend = get_trend(dxy_change)

# US10Y
current_us10y, _, us10y_change = get_latest_metric(us10y)
peak_us10y = float(us10y.max())
us10y_trend = get_trend(us10y_change)

# PMI    
current_china_pmi, prev_china_pmi, china_pmi_change = get_latest_metric(china_pmi["Value"])
china_status = get_pmi_status(current_china_pmi)
current_us_pmi, prev_us_pmi, us_pmi_change = get_latest_metric(us_pmi["Value"])
us_status = get_pmi_status(current_us_pmi)

# Copper
current_copper, _, copper_change = get_latest_metric(copper_price)
peak_copper = float(copper_price.max())
copper_trend = get_trend(copper_change)

# Iron
current_iron, _, iron_change = get_latest_metric(iron_price["Value"])
peak_iron = float(iron_price["Value"].max())
iron_trend = get_trend(iron_change)

# Nickel
current_nickel, _, nickel_change = get_latest_metric(nickel_price["Value"])
peak_nickel = float(nickel_price["Value"].max())
nickel_trend = get_trend(nickel_change)

# Gold
current_gold, _, gold_change = get_latest_metric(gold_price)
peak_gold = float(gold_price.max())
gold_trend = get_trend(gold_change)

# Silver
current_silver, _, silver_change = get_latest_metric(silver_price)
peak_silver = float(silver_price.max())
silver_trend = get_trend(silver_change)

# Oil
current_oil, _, oil_change = get_latest_metric(oil_price)
peak_oil = float(oil_price.max())
oil_trend = get_trend(oil_change)

# Gas
current_gas, _, gas_change = get_latest_metric(gas_price)
peak_gas = float(gas_price.max())
gas_trend = get_trend(gas_change)

# BI Rate
current_bi_rate, _, bi_rate_change = get_latest_metric(bi_rate)

# endregion
# ============================================================================================================
# region ANALYSIS
# ============================================================================================================

render_global_macro(
    fed_rate=fed_rate,
    dxy_close=dxy_close,
    us10y=us10y,
    current_rate=current_rate,
    rate_change=rate_change,
    rate_trend=rate_trend,
    peak_rate=peak_rate,
    current_dxy=current_dxy,
    dxy_change=dxy_change,
    dxy_trend=dxy_trend,
    peak_dxy=peak_dxy,
    current_us10y=current_us10y,
    us10y_change=us10y_change,
    us10y_trend=us10y_trend,
    peak_us10y=peak_us10y,
)

render_manufacturing(
    china_pmi=china_pmi,
    us_pmi=us_pmi,
    current_china_pmi=current_china_pmi,
    prev_china_pmi=prev_china_pmi,
    china_pmi_change=china_pmi_change,
    china_status=china_status,
    current_us_pmi=current_us_pmi,
    prev_us_pmi=prev_us_pmi,
    us_pmi_change=us_pmi_change,
    us_status=us_status
)

render_industrial_metals(
    copper_price=copper_price,
    iron_price=iron_price,
    nickel_price=nickel_price,
    current_copper=current_copper,
    copper_change=copper_change,
    copper_trend=copper_trend,
    peak_copper=peak_copper,
    current_iron=current_iron,
    iron_change=iron_change,
    iron_trend=iron_trend,
    peak_iron=peak_iron,
    current_nickel=current_nickel,
    nickel_change=nickel_change,
    nickel_trend=nickel_trend,
    peak_nickel=peak_nickel
)

render_precious_metals(
    gold_price=gold_price,
    silver_price=silver_price,
    current_gold=current_gold,
    gold_change=gold_change,
    gold_trend=gold_trend,
    peak_gold=peak_gold,
    current_silver=current_silver,
    silver_change=silver_change,
    silver_trend=silver_trend,
    peak_silver=peak_silver
)

render_energy(
    oil_price=oil_price,
    gas_price=gas_price,
    current_oil=current_oil,
    oil_change=oil_change,
    oil_trend=oil_trend,
    peak_oil=peak_oil,
    current_gas=current_gas,
    gas_change=gas_change,
    gas_trend=gas_trend,
    peak_gas=peak_gas,
)

render_indonesia()

# endregion