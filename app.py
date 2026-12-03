investment-robo-advisor/
│
├── app.py
│
└── requirements.txt
2. app.py

python

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# -------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------

st.set_page_config(
    page_title="Investment Robo Advisor",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #12355b;
}
h2, h3 {
    color: #1d4e89;
}
.metric-card {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
.stButton>button {
    background-color: #12355b;
    color: white;
    border-radius: 8px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# HEADER
# -------------------------------------------------

st.title("📈 Investment Robo Advisor")

st.markdown("""
### Smart Portfolio Allocation & Investment Planning

Build an illustrative investment portfolio based on your
financial goals, investment horizon, and risk tolerance.
""")

st.divider()

# -------------------------------------------------
# SIDEBAR: USER INPUTS
# -------------------------------------------------

st.sidebar.header("👤 Investor Profile")

currency = st.sidebar.selectbox(
    "Currency",
    ["USD", "PKR", "GBP", "EUR", "INR"]
)

initial_investment = st.sidebar.number_input(
    "Initial Investment",
    min_value=0.0,
    value=10000.0,
    step=1000.0
)

monthly_investment = st.sidebar.number_input(
    "Monthly Investment",
    min_value=0.0,
    value=500.0,
    step=100.0
)

investment_years = st.sidebar.slider(
    "Investment Horizon (Years)",
    min_value=1,
    max_value=40,
    value=10
)

age = st.sidebar.slider(
    "Your Age",
    min_value=18,
    max_value=80,
    value=30
)

risk_tolerance = st.sidebar.selectbox(
    "Risk Tolerance",
    [
        "Conservative",
        "Moderate",
        "Aggressive"
    ]
)

investment_goal = st.sidebar.selectbox(
    "Investment Goal",
    [
        "Wealth Creation",
        "Retirement Planning",
        "Capital Preservation",
        "Passive Income",
        "Education Planning"
    ]
)

st.sidebar.divider()

# -------------------------------------------------
# PORTFOLIO ALLOCATION
# -------------------------------------------------

portfolio_profiles = {

    "Conservative": {
        "Stocks": 20,
        "Bonds": 50,
        "Gold": 15,
        "Cash": 15
    },

    "Moderate": {
        "Stocks": 50,
        "Bonds": 30,
        "Gold": 10,
        "Cash": 10
    },

    "Aggressive": {
        "Stocks": 75,
        "Bonds": 10,
        "Gold": 10,
        "Cash": 5
    }
}

allocation = portfolio_profiles[risk_tolerance]

# -------------------------------------------------
# EXPECTED RETURNS
# -------------------------------------------------

# Illustrative annual nominal assumptions.
# These are not forecasts or guaranteed returns.

asset_returns = {
    "Stocks": 0.09,
    "Bonds": 0.05,
    "Gold": 0.06,
    "Cash": 0.03
}

asset_volatility = {
    "Stocks": 0.18,
    "Bonds": 0.06,
    "Gold": 0.15,
    "Cash": 0.01
}

# Weighted expected portfolio return

expected_return = sum(
    allocation[asset] / 100 * asset_returns[asset]
    for asset in allocation
)

expected_volatility = np.sqrt(
    sum(
        (allocation[asset] / 100 * asset_volatility[asset]) ** 2
        for asset in allocation
    )
)

# -------------------------------------------------
# PORTFOLIO PROJECTION FUNCTION
# -------------------------------------------------

def calculate_projection(
    initial,
    monthly,
    years,
    annual_return
):

    monthly_rate = annual_return / 12
    total_months = years * 12

    balance = initial

    records = []

    for month in range(total_months + 1):

        if month > 0:
            balance *= (1 + monthly_rate)
            balance += monthly

        records.append({
            "Month": month,
            "Investment Value": balance,
            "Invested Capital": (
                initial + monthly * month
            )
        })

    return pd.DataFrame(records)


# -------------------------------------------------
# RISK PROFILE DESCRIPTION
# -------------------------------------------------

risk_descriptions = {
    "Conservative":
        "Focuses on capital preservation and relatively "
        "stable investments. Higher bond and cash allocation.",

    "Moderate":
        "Balances growth and stability through diversified "
        "exposure to equities, bonds, gold, and cash.",

    "Aggressive":
        "Prioritizes long-term capital growth with greater "
        "equity exposure and potentially larger fluctuations."
}

# -------------------------------------------------
# GENERATE PORTFOLIO
# -------------------------------------------------

if st.button("Generate My Investment Plan"):

    if initial_investment <= 0 and monthly_investment <= 0:

        st.error(
            "Please enter an initial investment or "
            "monthly investment greater than zero."
        )

    else:

        st.session_state["generated"] = True

        st.session_state["initial"] = initial_investment
        st.session_state["monthly"] = monthly_investment
        st.session_state["years"] = investment_years
        st.session_state["risk"] = risk_tolerance
        st.session_state["goal"] = investment_goal
        st.session_state["currency"] = currency
        st.session_state["age"] = age

# -------------------------------------------------
# DISPLAY RESULTS
# -------------------------------------------------

if st.session_state.get("generated", False):

    initial = st.session_state["initial"]
    monthly = st.session_state["monthly"]
    years = st.session_state["years"]
    risk = st.session_state["risk"]
    goal = st.session_state["goal"]
    currency = st.session_state["currency"]
    age = st.session_state["age"]

    allocation = portfolio_profiles[risk]

    expected_return = sum(
        allocation[a] / 100 * asset_returns[a]
        for a in allocation
    )

    expected_volatility = np.sqrt(
        sum(
            (allocation[a] / 100 * asset_volatility[a]) ** 2
            for a in allocation
        )
    )

    projection = calculate_projection(
        initial,
        monthly,
        years,
        expected_return
    )

    final_value = projection["Investment Value"].iloc[-1]

    total_invested = initial + monthly * years * 12

    estimated_gain = final_value - total_invested

    # ---------------------------------------------
    # INVESTOR SUMMARY
    # ---------------------------------------------

    st.divider()

    st.header("📊 Your Investment Dashboard")

    st.success(
        f"Your {risk} portfolio has been generated successfully."
    )

    st.info(risk_descriptions[risk])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Initial Investment",
        f"{currency} {initial:,.2f}"
    )

    col2.metric(
        "Monthly Contribution",
        f"{currency} {monthly:,.2f}"
    )

    col3.metric(
        "Expected Annual Return",
        f"{expected_return * 100:.2f}%"
    )

    col4.metric(
        "Estimated Portfolio Value",
        f"{currency} {final_value:,.2f}"
    )

    # ---------------------------------------------
    # INVESTMENT ALLOCATION
    # ---------------------------------------------

    st.divider()

    st.header("1. Recommended Asset Allocation")

    allocation_df = pd.DataFrame({
        "Asset": list(allocation.keys()),
        "Allocation (%)": list(allocation.values())
    })

    allocation_df["Investment Amount"] = (
        allocation_df["Allocation (%)"] / 100
        * initial
    )

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            allocation_df,
            names="Asset",
            values="Allocation (%)",
            hole=0.45,
            title="Portfolio Diversification",
            color_discrete_sequence=[
                "#2563eb",
                "#16a34a",
                "#eab308",
                "#64748b"
            ]
        )

        fig.update_traces(
            textposition="inside",
            textinfo="label+percent"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        st.subheader("Portfolio Breakdown")

        display_df = allocation_df.copy()

        display_df["Allocation (%)"] = (
            display_df["Allocation (%)"].astype(str) + "%"
        )

        display_df["Investment Amount"] = (
            currency + " " +
            allocation_df["Investment Amount"].map(
                lambda x: f"{x:,.2f}"
            )
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Allocation amounts are calculated against "
            "the initial investment only."
        )

    # ---------------------------------------------
    # GROWTH PROJECTION
    # ---------------------------------------------

    st.divider()

    st.header("2. Investment Growth Projection")

    fig_growth = go.Figure()

    fig_growth.add_trace(
        go.Scatter(
            x=projection["Month"] / 12,
            y=projection["Investment Value"],
            name="Projected Portfolio Value",
            mode="lines",
            fill="tozeroy",
            line=dict(
                color="#2563eb",
                width=3
            )
        )
    )

    fig_growth.add_trace(
        go.Scatter(
            x=projection["Month"] / 12,
            y=projection["Invested Capital"],
            name="Total Contributions",
            mode="lines",
            line=dict(
                color="#16a34a",
                dash="dash",
                width=2
            )
        )
    )

    fig_growth.update_layout(
        title="Projected Investment Growth",
        xaxis_title="Years",
        yaxis_title=f"Portfolio Value ({currency})",
        hovermode="x unified",
        template="plotly_white"
    )

    st.plotly_chart(
        fig_growth,
        use_container_width=True
    )

    # ---------------------------------------------
    # FINANCIAL SUMMARY
    # ---------------------------------------------

    st.header("3. Investment Performance Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Contributions",
        f"{currency} {total_invested:,.2f}"
    )

    col2.metric(
        "Estimated Investment Gain",
        f"{currency} {estimated_gain:,.2f}"
    )

    col3.metric(
        "Illustrative Annual Volatility",
        f"{expected_volatility * 100:.2f}%"
    )

    # ---------------------------------------------
    # INVESTMENT MILESTONES
    # ---------------------------------------------

    st.divider()

    st.header("4. Investment Milestones")

    milestone_years = [
        y for y in [1, 3, 5, 10, 15, 20, 30, 40]
        if y <= years
    ]

    milestone_data = []

    for y in milestone_years:

        month = y * 12

        value = projection.loc[
            projection["Month"] == month,
            "Investment Value"
        ].iloc[0]

        milestone_data.append({
            "Year": y,
            "Projected Value": f"{currency} {value:,.2f}"
        })

    st.dataframe(
        pd.DataFrame(milestone_data),
        use_container_width=True,
        hide_index=True
    )

    # ---------------------------------------------
    # RISK DISCLOSURE
    # ---------------------------------------------

    st.divider()

    st.header("5. Risk Assessment")

    st.write(f"**Investor Age:** {age}")

    st.write(f"**Investment Goal:** {goal}")

    st.write(f"**Risk Profile:** {risk}")

    st.write(
        f"**Illustrative Portfolio Volatility:** "
        f"{expected_volatility * 100:.2f}%"
    )

    if risk == "Conservative":

        st.warning(
            "Even conservative portfolios can lose value. "
            "Bond prices and inflation can affect returns."
        )

    elif risk == "Moderate":

        st.warning(
            "Moderate portfolios can experience market "
            "declines, including losses in equity markets."
        )

    else:

        st.warning(
            "Aggressive portfolios can experience substantial "
            "short-term losses and require a long-term outlook."
        )

    # ---------------------------------------------
    # DOWNLOAD PORTFOLIO REPORT
    # ---------------------------------------------

    st.divider()

    st.header("6. Download Your Investment Report")

    report = allocation_df.to_csv(index=False)

    st.download_button(
        label="Download Portfolio Allocation (CSV)",
        data=report,
        file_name="investment_portfolio.csv",
        mime="text/csv"
    )

    projection_csv = projection.to_csv(index=False)

    st.download_button(
        label="Download Investment Projection (CSV)",
        data=projection_csv,
        file_name="investment_projection.csv",
        mime="text/csv"
    )

    # ---------------------------------------------
    # DISCLAIMER
    # ---------------------------------------------

    st.divider()

    st.caption("""
    DISCLAIMER:

    This application is an educational investment planning
    demonstration. Portfolio allocations and return assumptions
    are illustrative and are not personalized regulated
    investment recommendations.

    Actual returns may differ significantly from projections.
    Investment values can decline, and capital is not guaranteed.

    The application does not consider taxes, fees, inflation,
    exchange-rate fluctuations, liquidity needs, or individual
    financial circumstances.

    Past or assumed returns do not guarantee future performance.
    Consult a qualified financial professional before making
    investment decisions.
    """)

else:

    st.info(
        "Enter your investor profile in the sidebar and click "
        "'Generate My Investment Plan' to get started."
    )

    st.subheader("What this Robo Advisor offers")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 🎯")
        st.write("**Risk Profiling**")
        st.write(
            "Choose a conservative, moderate, or aggressive "
            "investment strategy."
        )

    with col2:
        st.markdown("### 📊")
        st.write("**Portfolio Allocation**")
        st.write(
            "Visualize an illustrative diversified portfolio "
            "across different asset classes."
        )

    with col3:
        st.markdown("### 📈")
        st.write("**Wealth Projection**")
        st.write(
            "Estimate potential investment growth over "
            "your selected investment horizon."
        )
