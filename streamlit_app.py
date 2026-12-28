import math
import streamlit as st

st.set_page_config(page_title="Korea Stress DSR Scenario Explorer", layout="wide")
st.title("Korea Stress DSR Scenario Explorer")
st.write(
    "Estimate how income, existing annual debt payments, interest rate, "
    "loan term, and a stress-rate add-on affect a mortgage limit under a DSR cap."
)
st.warning(
    "Educational scenario only. This is not a bank approval and does not replace "
    "current Korean regulation or lender review."
)

left, right = st.columns(2)
with left:
    income = st.number_input("Annual income (KRW)", min_value=1_000_000, value=70_000_000, step=1_000_000)
    existing = st.number_input("Existing annual debt payments (KRW)", min_value=0, value=6_000_000, step=500_000)
    dsr_cap = st.slider("DSR cap (%)", 10, 60, 40) / 100
with right:
    rate = st.number_input("Mortgage interest rate (%)", min_value=0.1, value=4.2, step=0.1) / 100
    stress = st.number_input("Stress-rate add-on (%p)", min_value=0.0, value=1.5, step=0.1) / 100
    years = st.slider("Loan term (years)", 5, 40, 30)

available = max(income * dsr_cap - existing, 0)
monthly_budget = available / 12
months = years * 12

def principal(monthly_payment, annual_rate, months):
    monthly_rate = annual_rate / 12
    if monthly_rate == 0:
        return monthly_payment * months
    return monthly_payment * (1 - (1 + monthly_rate) ** -months) / monthly_rate

base_limit = principal(monthly_budget, rate, months)
stress_limit = principal(monthly_budget, rate + stress, months)

a, b, c = st.columns(3)
a.metric("Annual payment room", f"{available:,.0f} KRW")
b.metric("Estimated limit before stress", f"{base_limit:,.0f} KRW")
c.metric("Estimated limit with stress rate", f"{stress_limit:,.0f} KRW")
st.write(f"Stress assumption reduces the estimate by {base_limit - stress_limit:,.0f} KRW in this scenario.")

st.subheader("Research records and method")
st.markdown(
    """
- [Resimanor housing finance and DSR data center](https://resimanor.com/housing-finance-dsr-data/)
- [Mendeley Data record](https://doi.org/10.17632/xssjnmrhh4.1)
- [Citation policy](https://resimanor.com/citation-policy/)

The calculation uses a standard amortizing-loan payment formula. The stress-rate add-on is applied to the interest rate used for affordability testing. Fees, taxes, insurance, collateral value, credit review, and lender-specific rules are excluded.
"""
)
