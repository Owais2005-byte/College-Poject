import streamlit as st
import pandas as pd

# ===============================
# 🌟 PREMIUM UI CONFIGURATION
# ===============================
st.set_page_config(
    page_title="Aficionado Coffee Analytics",
    page_icon="☕",
    layout="wide"
)

# Custom CSS for premium look
st.markdown("""
<style>
/* Background */
.stApp {
    background-color: #f5f6fa;
}

/* Card container */
.card {
    background: white;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.09);
    margin-bottom: 18px;
}

/* Title */
.title-text {
    font-size: 42px;
    font-weight: 700;
    color: #2d3436;
}

/* Subheading */
.sub-text {
    font-size: 20px;
    color: #636e72;
    margin-bottom: 20px;
}

/* Dropdown */
.stSelectbox > div > div {
    border-radius: 8px;
}

/* Metric value styling */
.metric-value {
    font-size: 30px;
    font-weight: bold;
    color: #0984e3;
}
</style>
""", unsafe_allow_html=True)


# ===============================
# 🔵 HEADER
# ===============================
st.markdown('<p class="title-text">☕ Coffee Shop Sales Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-text">Upload your file → Choose cost assumption → View analytics</p>', unsafe_allow_html=True)


# ===============================
# 📤 FILE UPLOADER
# ===============================
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    file = st.file_uploader("Upload Excel File", type=["xlsx"])
    st.markdown("</div>", unsafe_allow_html=True)


# ===============================
# 🧮 COST ASSUMPTION DROPDOWN
# ===============================
with st.container():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    cost_choice = st.selectbox(
        "Select Cost Assumption",
        ["50%", "60%", "65% (recommended)", "70%"]
    )

    # convert to number
    cost_percent = float(cost_choice.replace("%", "").replace("(recommended)", "")) / 100

    st.markdown("</div>", unsafe_allow_html=True)


# ===============================
# 📊 PROCESS DATA AFTER UPLOAD
# ===============================
if file:
    df = pd.read_excel(file)

    with st.container():
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("📄 Preview of Data")
        st.dataframe(df.head())
        st.markdown("</div>", unsafe_allow_html=True)

    # Compute revenue
    df["revenue"] = df["transaction_qty"] * df["unit_price"]

    # Cost & Profit
    df["cost"] = df["revenue"] * cost_percent
    df["profit"] = df["revenue"] - df["cost"]

    # ===============================
    # 🔢 METRICS
    # ===============================
    total_revenue = df["revenue"].sum()
    total_profit = df["profit"].sum()
    total_transactions = df["transaction_id"].count()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### Total Revenue")
        st.markdown(f"<p class='metric-value'>₹{total_revenue:,.2f}</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### Total Profit")
        st.markdown(f"<p class='metric-value'>₹{total_profit:,.2f}</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col3:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### Total Transactions")
        st.markdown(f"<p class='metric-value'>{total_transactions:,}</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # ===============================
    # 📦 DOWNLOAD PROCESSED FILE
    # ===============================
    with st.container():
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("⬇ Download Processed Data")

        output = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download CSV",
            data=output,
            file_name="processed_sales.csv",
            mime="text/csv"
        )
        st.markdown("</div>", unsafe_allow_html=True)