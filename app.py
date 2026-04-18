import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("📊 Interactive Sales Dashboard")
st.markdown("Analyze monthly sales performance with filters and visual insights.")

# -----------------------------
# SAMPLE DATA (you can replace this with your dataset)
# -----------------------------
data = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Sales": [100, 150, 200, 250, 300, 280],
    "Expenses": [80, 120, 160, 200, 240, 230],
    "Region": ["East", "West", "North", "South", "East", "West"]
})

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("🔍 Filter Data")

selected_region = st.sidebar.multiselect(
    "Select Region",
    options=data["Region"].unique(),
    default=data["Region"].unique()
)

filtered_data = data[data["Region"].isin(selected_region)]

# -----------------------------
# KPIs (METRICS)
# -----------------------------
total_sales = filtered_data["Sales"].sum()
total_expenses = filtered_data["Expenses"].sum()
profit = total_sales - total_expenses

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", f"{total_sales}")
col2.metric("💸 Total Expenses", f"{total_expenses}")
col3.metric("📈 Profit", f"{profit}")

# -----------------------------
# LINE CHART (Sales Trend)
# -----------------------------
st.subheader("📈 Sales Trend")

fig1, ax1 = plt.subplots()
ax1.plot(filtered_data["Month"], filtered_data["Sales"], marker='o')
ax1.set_xlabel("Month")
ax1.set_ylabel("Sales")
ax1.set_title("Monthly Sales Trend")

st.pyplot(fig1)

# -----------------------------
# BAR CHART (Sales vs Expenses)
# -----------------------------
st.subheader("📊 Sales vs Expenses")

fig2, ax2 = plt.subplots()
x = np.arange(len(filtered_data["Month"]))

ax2.bar(x - 0.2, filtered_data["Sales"], width=0.4)
ax2.bar(x + 0.2, filtered_data["Expenses"], width=0.4)

ax2.set_xticks(x)
ax2.set_xticklabels(filtered_data["Month"])
ax2.set_xlabel("Month")
ax2.set_ylabel("Amount")
ax2.set_title("Sales vs Expenses")

st.pyplot(fig2)

# -----------------------------
# DATA TABLE
# -----------------------------
st.subheader("📋 Data Table")
st.dataframe(filtered_data)

# -----------------------------
# DOWNLOAD BUTTON
# -----------------------------
st.subheader("⬇ Download Data")

csv = filtered_data.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download CSV",
    data=csv,
    file_name='sales_data.csv',
    mime='text/csv',
)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.markdown("✅ Developed using Streamlit")
