import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Cart2Insights Dashboard",
    layout="wide"
)

st.title("Cart2Insights - E-Commerce Dashboard")
st.subheader("Brazilian E-Commerce Data Analysis")

# Load datasets
orders = pd.read_csv("olist_orders_dataset.csv")
customers = pd.read_csv("olist_customers_dataset.csv")
reviews = pd.read_csv("olist_order_reviews_dataset.csv")
items = pd.read_csv("olist_order_items_dataset.csv")
products = pd.read_csv("olist_products_dataset.csv")

# Convert dates
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

# KPI Metrics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Orders", len(orders))

with col2:
    st.metric("Total Customers", len(customers))

with col3:
    st.metric("Total Reviews", len(reviews))

st.divider()

# Monthly Orders
st.subheader("Monthly Orders Trend")

monthly = orders.groupby(
    orders["order_purchase_timestamp"].dt.to_period("M")
).size()

monthly.index = monthly.index.astype(str)

st.line_chart(monthly)

# Product Category Analysis
st.subheader("Product Category Analysis")

category = items.merge(products, on="product_id")

category_counts = category["product_category_name"].value_counts().head(10)

st.bar_chart(category_counts)

# Customer Review Analysis
st.subheader("Customer Review Score Analysis")

review_counts = reviews["review_score"].value_counts().sort_index()

st.bar_chart(review_counts)

st.success("Dashboard Loaded Successfully!")

streamlit dasboard link :
( click below link to view streamlit dasboard )
Local URL: http://localhost:8501
Network URL: http://10.207.129.66:8501
