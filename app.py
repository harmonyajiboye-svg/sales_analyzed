import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sales Analysis Dashboard", page_icon="📊", layout="wide")
st.title("📊 Harmony Analysis Dashboard")
st.caption("Demo dashboard using a small, pre-analysed mock sales dataset.")

@st.cache_data
def load_data():
    return pd.read_csv("mock_sales_analyzed.csv", parse_dates=["Date"])

df = load_data()

st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Select region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
products = st.sidebar.multiselect("Select product", sorted(df["Product"].unique()), default=sorted(df["Product"].unique()))
filtered = df[df["Region"].isin(regions) & df["Product"].isin(products)]

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

revenue = filtered["Revenue_NGN"].sum()
profit = filtered["Profit_NGN"].sum()
units = filtered["Quantity"].sum()
avg_order = filtered["Revenue_NGN"].mean()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total revenue", f"₦{revenue:,.0f}")
c2.metric("Total profit", f"₦{profit:,.0f}")
c3.metric("Units sold", f"{units:,}")
c4.metric("Average transaction", f"₦{avg_order:,.0f}")

st.subheader("Revenue by product")
product_revenue = filtered.groupby("Product")["Revenue_NGN"].sum().sort_values(ascending=False)
st.bar_chart(product_revenue)

st.subheader("Revenue by region")
region_revenue = filtered.groupby("Region")["Revenue_NGN"].sum().sort_values(ascending=False)
st.bar_chart(region_revenue)

st.subheader("Sales records")
st.dataframe(filtered, use_container_width=True)

st.download_button(
    "Download filtered data as CSV",
    filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)
