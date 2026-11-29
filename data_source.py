"""
Data Layer
This Module is responsible for retrieving all data used by the Investment Framework Dashboard.
Principles:
- Official Source first
- Free Source preferred
- Return clean pandas Dataframe or Series
"""

import pandas as pd
import yfinance as yf
from fredapi import Fred
from pathlib import Path
from config import FRED_API_KEY

# FRED API
fred = Fred(api_key=FRED_API_KEY)

# Local Dataset
BASE_DIR = Path(__file__).resolve().parent
macro_dataset = BASE_DIR / "data" / "macro_dataset.xlsx"

def get_fred_rate(start_date="2015-01-01"):
    """
    Retrieve Federal Funds Rate from FRED.
    """
    return fred.get_series(
        "FEDFUNDS",
        observation_start=start_date
    )

def get_dxy(period="5y"):
    """
    Retrieve US Dollar Index (DXY) from yahoo finance.
    """
    dxy = yf.download(
        "DX-Y.NYB",
        period=period,
        auto_adjust=True,
        progress=False
    )
    return dxy["Close"].squeeze()

def get_us10y(start_date="2015-01-01"):
    """
    Retrieve US 10Y Treasury Yield from FRED.
    """
    us10y = fred.get_series(
        "DGS10",
        observation_start=start_date
    )
    return us10y.dropna()

def get_pmi(country=None):
    """
    Retrieve PMI data from local excel dataset
    Source:
    - China: National Bureau of Statistics (NBS)
    - US: ISM Manufacturing PMI
    """
    pmi = pd.read_excel(macro_dataset, sheet_name="PMI")
    if country:
        pmi = pmi[pmi["Country"] == country]
    return pmi

def get_copper(period="5y"):
    """
    Retrieve Copper Index from yahoo finance.
    """
    copper = yf.download(
        "HG=F",
        period=period,
        auto_adjust=True,
        progress=False
    )
    return copper["Close"].squeeze()

def get_iron():
    """
    Retrieve Iron Ore from local datase
    """
    commodity = pd.read_excel(macro_dataset, sheet_name="Commodity")
    iron = commodity[commodity["Commodity"] == "Iron Ore"].copy()
    iron["Date"] = pd.to_datetime(iron["Date"])
    iron = iron.sort_values("Date")
    return iron

def get_nickel():
    """
    Retrieve Nickel Ore from local datase
    """
    commodity = pd.read_excel(macro_dataset, sheet_name="Commodity")
    nickel = commodity[commodity["Commodity"] == "Nickel"].copy()
    nickel["Date"] = pd.to_datetime(nickel["Date"])
    nickel = nickel.sort_values("Date")
    return nickel

def get_gold(period="5y"):
    """
    Retrieve Gold Index from yahoo finance.
    """
    gold = yf.download(
        "GC=F",
        period=period,
        auto_adjust=True,
        progress=False
    )
    return gold["Close"].squeeze()

def get_silver(period="5y"):
    """
    Retrieve Silver Index from yahoo finance.
    """
    silver = yf.download(
        "SI=F",
        period=period,
        auto_adjust=True,
        progress=False
    )
    return silver["Close"].squeeze()

def get_oil(period="5y"):
    """
    Retrieve Oil Index from yahoo finance.
    """
    oil = yf.download(
        "CL=F",
        period=period,
        auto_adjust=True,
        progress=False
    )
    return oil["Close"].squeeze()

def get_natural_gas(period="5y"):
    """
    Retrieve Natural Gas Index from yahoo finance.
    """
    natural_gas = yf.download(
        "NG=F",
        period=period,
        auto_adjust=True,
        progress=False
    )
    return natural_gas["Close"].squeeze()

def get_bi_rate():
    df = pd.read_excel(
        macro_dataset,
        sheet_name="BI Rate"
    )

    df["Date"] = pd.to_datetime(
        df["Date"],
        format="%Y-%m"
    )

    df = df.sort_values("Date")

    return df.set_index("Date")["Value"]