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
    """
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
