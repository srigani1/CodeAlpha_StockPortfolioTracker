import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Stock Portfolio Tracker",
    page_icon="📈",
    layout="wide"
)

# ---------------- CSS ----------------

st.markdown("""
<style>

.stApp{
    background: linear-gradient(
        135deg,
        #0f172a,
        #1e293b
    );
}

.title{
    text-align:center;
    font-size:48px;
    font-weight:bold;
    color:#00ffcc;
}

.metric{
    text-align:center;
    font-size:24px;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- STOCK DATA ----------------

STOCKS = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 180,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 140,
    "META": 520
}

# ---------------- SESSION STATE ----------------

if "portfolio" not in st.session_state:
    st.session_state.portfolio = []

# ---------------- HEADER ----------------

st.markdown(
    '<div class="title">📈 Stock Portfolio Tracker</div>',
    unsafe_allow_html=True
)

st.write("")

# ---------------- INPUTS ----------------

col1, col2, col3 = st.columns(3)

with col1:
    stock = st.selectbox(
        "Select Stock",
        list(STOCKS.keys())
    )

with col2:
    quantity = st.number_input(
        "Quantity",
        min_value=1,
        value=1
    )

with col3:
    st.write("")
    st.write("")

    if st.button("➕ Add Stock"):

        price = STOCKS[stock]

        investment = quantity * price

        st.session_state.portfolio.append({
            "Stock": stock,
            "Price": price,
            "Quantity": quantity,
            "Investment": investment
        })

# ---------------- TABLE ----------------

if st.session_state.portfolio:

    df = pd.DataFrame(
        st.session_state.portfolio
    )

    total_value = df["Investment"].sum()

    st.metric(
        "💰 Total Portfolio Value",
        f"${total_value:,.2f}"
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    # ---------- PIE CHART ----------

    st.subheader("📊 Portfolio Distribution")

    fig, ax = plt.subplots()

    ax.pie(
        df["Investment"],
        labels=df["Stock"],
        autopct="%1.1f%%"
    )

    st.pyplot(fig)

    # ---------- CSV DOWNLOAD ----------

    csv = df.to_csv(index=False)

    st.download_button(
        "⬇ Download Portfolio CSV",
        csv,
        "portfolio.csv",
        "text/csv"
    )

    # ---------- RESET ----------

    if st.button("🗑 Clear Portfolio"):

        st.session_state.portfolio = []

        st.rerun()

else:

    st.info(
        "Add stocks to build your portfolio."
    )
