
import pandas as pd

# Load customer dataset
customers = pd.read_csv("olist_customers_dataset.csv")

# Display first 5 rows
print("CUSTOMER DATASET")
print(customers.head())

# Display dataset information
print("\nCUSTOMER DATASET SHAPE:")
print(customers.shape)

print("\nCUSTOMER COLUMN NAMES:")
print(customers.columns.tolist())

# Check missing values
print("\nCUSTOMER MISSING VALUES:")
print(customers.isnull().sum())

# Check duplicate records
print("\nCUSTOMER DUPLICATE RECORDS:")
print(customers.duplicated().sum())
# Load geolocation dataset
geolocation = pd.read_csv("olist_geolocation_dataset.csv")

print("\nGEOLOCATION DATASET:")
print(geolocation.head())

print("\nGEOLOCATION SHAPE:")
print(geolocation.shape)

print("\nGEOLOCATION COLUMNS:")
print(geolocation.columns.tolist())
# Check geolocation missing values
print("\nGEOLOCATION MISSING VALUES:")
print(geolocation.isnull().sum())

# Check geolocation duplicate records
print("\nGEOLOCATION DUPLICATE RECORDS:")
print(geolocation.duplicated().sum())

# Check geolocation data types
print("\nGEOLOCATION DATA TYPES:")
print(geolocation.dtypes)

# Remove duplicate records
geolocation = geolocation.drop_duplicates()

# Check shape after removing duplicates
print("\nGEOLOCATION SHAPE AFTER REMOVING DUPLICATES:")
print(geolocation.shape)

# Verify duplicate records
print("\nDUPLICATES AFTER CLEANING:")
print(geolocation.duplicated().sum())

# Save cleaned geolocation dataset
geolocation.to_csv(
    "olist_geolocation_cleaned.csv",
    index=False
)

print("\nCLEANED GEOLOCATION DATASET SAVED SUCCESSFULLY!")

# =====================================
# CUSTOMER DATASET ANALYSIS
# =====================================

# Load customer dataset
customers = pd.read_csv("olist_customers_dataset.csv")

# Check dataset shape
print("\nCUSTOMER DATASET SHAPE:")
print(customers.shape)

# Check column names
print("\nCUSTOMER DATASET COLUMNS:")
print(customers.columns.tolist())

# Check first 5 records
print("\nCUSTOMER DATASET FIRST 5 RECORDS:")
print(customers.head())

# Check customer dataset shape
print("\nCUSTOMER DATASET SHAPE:")
print(customers.shape)

# Check missing values
print("\nCUSTOMER MISSING VALUES:")
print(customers.isnull().sum())

# Check duplicate records
print("\nCUSTOMER DUPLICATE RECORDS:")
print(customers.duplicated().sum())

# Check data types
print("\nCUSTOMER DATA TYPES:")
print(customers.dtypes)

# Check duplicate customer IDs
print("\nDUPLICATE CUSTOMER IDs:")
print(customers["customer_id"].duplicated().sum())

# Remove duplicate records (safety check)
customers = customers.drop_duplicates()

# Save cleaned customer dataset
customers.to_csv(
    "olist_customers_cleaned.csv",
    index=False
)

print("\nCLEANED CUSTOMER DATASET SHAPE:")
print(customers.shape)

print("\nCLEANED CUSTOMER DATASET SAVED SUCCESSFULLY!")

# ==================================
# ORDERS DATASET ANALYSIS
# ==================================

# Load orders dataset
orders = pd.read_csv("olist_orders_dataset.csv")

# Check dataset shape
print("\nORDERS DATASET SHAPE:")
print(orders.shape)

# Check column names
print("\nORDERS DATASET COLUMNS:")
print(orders.columns.tolist())

# Display first 5 records
print("\nORDERS DATASET FIRST 5 RECORDS:")
print(orders.head())

# Check missing values
print("\nORDERS MISSING VALUES:")
print(orders.isnull().sum())

# Check duplicate records
print("\nORDERS DUPLICATE RECORDS:")
print(orders.duplicated().sum())

# Check duplicate order IDs
print("\nDUPLICATE ORDER IDs:")
print(orders["order_id"].duplicated().sum())

# Check data types
print("\nORDERS DATA TYPES:")
print(orders.dtypes)


# Convert order timestamp columns to datetime

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Check updated data types
print("\nORDERS DATA TYPES AFTER CONVERSION:")
print(orders.dtypes)


# Convert order timestamp columns to datetime

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

# Check updated data types
print("\nORDERS DATA TYPES AFTER CONVERSION:")
print(orders.dtypes)

# Check missing values in orders dataset
print("\nORDERS MISSING VALUES:")
print(orders.isnull().sum())

# Remove duplicate order records
orders = orders.drop_duplicates(subset="order_id")

print("\nORDERS SHAPE AFTER CLEANING:")
print(orders.shape)

print("\nDUPLICATES AFTER CLEANING:")
print(orders["order_id"].duplicated().sum())

# Save cleaned orders dataset
orders.to_csv("olist_orders_cleaned.csv", index=False)

print("\nCLEANED ORDERS DATASET SAVED SUCCESSFULLY!")

# =====================================
# ORDER ITEMS DATASET
# =====================================

# Load order items dataset
order_items = pd.read_csv("olist_order_items_dataset.csv")

# Check dataset shape
print("\nORDER ITEMS DATASET SHAPE:")
print(order_items.shape)

# Check column names
print("\nORDER ITEMS DATASET COLUMNS:")
print(order_items.columns.tolist())

# Display first 5 records
print("\nORDER ITEMS FIRST 5 RECORDS:")
print(order_items.head())


# Check missing values
print("\nORDER ITEMS MISSING VALUES:")
print(order_items.isnull().sum())

# Check duplicate records
print("\nORDER ITEMS DUPLICATE RECORDS:")
print(order_items.duplicated().sum())

# Check data types
print("\nORDER ITEMS DATA TYPES:")
print(order_items.dtypes)

# Check duplicate order item IDs
print("\nDUPLICATE ORDER ITEM RECORDS:")
print(order_items.duplicated(
    subset=["order_id", "order_item_id"]
).sum())

# Convert shipping_limit_date to datetime
order_items["shipping_limit_date"] = pd.to_datetime(
    order_items["shipping_limit_date"],
    errors="coerce"
)

# Check updated data types
print("\nORDER ITEMS DATA TYPES AFTER CONVERSION:")
print(order_items.dtypes)

# Check missing values
print("\nORDER ITEMS MISSING VALUES:")
print(order_items.isnull().sum())

# Remove duplicate order-item records
order_items = order_items.drop_duplicates(
    subset=["order_id", "order_item_id"]
)

# Verify duplicates
print("\nDUPLICATES AFTER CLEANING:")
print(order_items.duplicated(
    subset=["order_id", "order_item_id"]
).sum())

# Check final shape
print("\nORDER ITEMS SHAPE AFTER CLEANING:")
print(order_items.shape)

# Save cleaned dataset
order_items.to_csv(
    "olist_order_items_cleaned.csv",
    index=False
)

print("\nCLEANED ORDER ITEMS DATASET SAVED SUCCESSFULLY!")

# ==========================================
# PAYMENTS DATASET CLEANING
# ==========================================

# Load payments dataset
payments = pd.read_csv("olist_order_payments_dataset.csv")

# Check dataset shape
print("\nPAYMENTS DATASET SHAPE:")
print(payments.shape)

# Check column names
print("\nPAYMENTS DATASET COLUMNS:")
print(payments.columns.tolist())

# Display first 5 records
print("\nPAYMENTS DATASET FIRST 5 RECORDS:")
print(payments.head())

# Check missing values
print("\nPAYMENTS MISSING VALUES:")
print(payments.isnull().sum())

# Check data types
print("\nPAYMENTS DATA TYPES:")
print(payments.dtypes)

# Check duplicate records
print("\nPAYMENTS DUPLICATE RECORDS:")
print(payments.duplicated().sum())

# ==========================================
# REVIEWS DATASET - DATA INSPECTION
# ==========================================

# Load reviews dataset
reviews = pd.read_csv("olist_order_reviews_dataset.csv")

# Check dataset shape
print("\nREVIEWS DATASET SHAPE:")
print(reviews.shape)

# Check column names
print("\nREVIEWS DATASET COLUMNS:")
print(reviews.columns.tolist())

# Display first 5 records
print("\nREVIEWS DATASET FIRST 5 RECORDS:")
print(reviews.head())

# Check data types
print("\nREVIEWS DATA TYPES:")
print(reviews.dtypes)

# Check duplicate records
print("\nREVIEWS DUPLICATE RECORDS:")
print(reviews.duplicated().sum())

# Check missing values
print("\nREVIEWS MISSING VALUES:")
print(reviews.isnull().sum())

# ==========================================
# REVIEWS DATASET - DATA CLEANING
# ==========================================

# Create a copy
reviews_cleaned = reviews.copy()

# Check and remove duplicate records
reviews_cleaned = reviews_cleaned.drop_duplicates()

# Convert date columns into datetime format
reviews_cleaned['review_creation_date'] = pd.to_datetime(
    reviews_cleaned['review_creation_date'],
    errors='coerce'
)

reviews_cleaned['review_answer_timestamp'] = pd.to_datetime(
    reviews_cleaned['review_answer_timestamp'],
    errors='coerce'
)

# Validate review scores
reviews_cleaned = reviews_cleaned[
    reviews_cleaned['review_score'].between(1, 5)
]

# Check missing values after cleaning
print("\nREVIEWS CLEANED MISSING VALUES:")
print(reviews_cleaned.isnull().sum())

# Check data types after cleaning
print("\nREVIEWS CLEANED DATA TYPES:")
print(reviews_cleaned.dtypes)

# Save cleaned dataset
reviews_cleaned.to_csv(
    "olist_order_reviews_cleaned.csv",
    index=False
)

print("\nREVIEWS DATASET CLEANING COMPLETED!")
print("Cleaned dataset shape:", reviews_cleaned.shape)


# ==========================================
# REVIEWS DATASET - DATA CLEANING
# ==========================================

reviews_cleaned = reviews.copy()

# Remove duplicate records
reviews_cleaned = reviews_cleaned.drop_duplicates()

# Convert date columns
reviews_cleaned['review_creation_date'] = pd.to_datetime(
    reviews_cleaned['review_creation_date']
)

reviews_cleaned['review_answer_timestamp'] = pd.to_datetime(
    reviews_cleaned['review_answer_timestamp']
)

# Validate review scores
reviews_cleaned = reviews_cleaned[
    reviews_cleaned['review_score'].between(1, 5)
]

# Check cleaned data
print("\nREVIEWS CLEANED MISSING VALUES:")
print(reviews_cleaned.isnull().sum())

print("\nREVIEWS CLEANED DATA TYPES:")
print(reviews_cleaned.dtypes)

# Save cleaned dataset
reviews_cleaned.to_csv(
    "olist_order_reviews_cleaned.csv",
    index=False
)

print("\nREVIEWS DATASET CLEANING COMPLETED!")
print("Cleaned dataset shape:", reviews_cleaned.shape)

# ==================================
# REVIEWS DATASET - EDA
# ==================================

import matplotlib.pyplot as plt

reviews = pd.read_csv("olist_order_reviews_cleaned.csv")

print("\nREVIEWS DATASET ANALYSIS")

# Review Score Distribution
print("\nREVIEW SCORE DISTRIBUTION:")
print(reviews["review_score"].value_counts().sort_index())

# Average Review Score
print("\nAVERAGE REVIEW SCORE:")
print(reviews["review_score"].mean())

# Review Score Visualization
reviews["review_score"].value_counts().sort_index().plot(
    kind="bar",
    title="Review Score Distribution",
    xlabel="Review Score",
    ylabel="Number of Reviews"
)

plt.tight_layout()
plt.show()

# ==================================
# CUSTOMER DATASET ANALYSIS
# ==================================

print("\nCUSTOMER DATASET ANALYSIS")

# Load cleaned customer dataset
customers = pd.read_csv("olist_customers_cleaned.csv")

# Dataset shape
print("\nCUSTOMER DATASET SHAPE:")
print(customers.shape)

# First 5 records
print("\nCUSTOMER DATASET:")
print(customers.head())

# Customer State Distribution
print("\nCUSTOMERS BY STATE:")
print(customers["customer_state"].value_counts().head(10))

# Plot Customer State Distribution
plt.figure(figsize=(10, 5))

customers["customer_state"].value_counts().head(10).plot(
    kind="bar",
    title="Top 10 Customer States"
)

plt.xlabel("State")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()

# ORDERS DATASET ANALYSIS

orders = pd.read_csv("olist_orders_cleaned.csv")

print("\nORDERS DATASET ANALYSIS")

# Order Status Distribution
print("\nORDER STATUS DISTRIBUTION:")
print(orders["order_status"].value_counts())

# Order Status Visualization
plt.figure(figsize=(8, 5))

orders["order_status"].value_counts().plot(
    kind="bar",
    title="Order Status Distribution"
)

plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()

# ORDER ITEMS DATASET ANALYSIS

order_items = pd.read_csv("olist_order_items_cleaned.csv")

print("\nORDER ITEMS DATASET ANALYSIS")

# Dataset Information
print("\nORDER ITEMS DATASET SHAPE:")
print(order_items.shape)

# Top 10 Most Sold Products
print("\nTOP 10 MOST SOLD PRODUCTS:")
print(order_items["product_id"].value_counts().head(10))

# Price Analysis
print("\nPRICE STATISTICS:")
print(order_items["price"].describe())

# Freight Value Analysis
print("\nFREIGHT VALUE STATISTICS:")
print(order_items["freight_value"].describe())

# Price Distribution Visualization
plt.figure(figsize=(8, 5))

order_items["price"].plot(
    kind="hist",
    bins=30,
    title="Product Price Distribution"
)

plt.xlabel("Product Price")
plt.ylabel("Number of Items")
plt.tight_layout()
plt.show()

# PRODUCTS DATASET ANALYSIS

products = pd.read_csv("olist_products_dataset.csv")

print("\nPRODUCTS DATASET ANALYSIS")

# Dataset Shape
print("\nPRODUCTS DATASET SHAPE:")
print(products.shape)

# Product Category Distribution
print("\nTOP 10 PRODUCT CATEGORIES:")
print(products["product_category_name"].value_counts().head(10))

# Product Weight Statistics
print("\nPRODUCT WEIGHT STATISTICS:")
print(products["product_weight_g"].describe())

# Product Category Visualization
plt.figure(figsize=(10, 5))

products["product_category_name"].value_counts().head(10).plot(
    kind="bar",
    title="Top 10 Product Categories"
)

plt.xlabel("Product Category")
plt.ylabel("Number of Products")
plt.tight_layout()
plt.show()

# OUTLIER ANALYSIS

print("\nOUTLIER ANALYSIS")

Q1 = order_items["price"].quantile(0.25)
Q3 = order_items["price"].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = order_items[
    (order_items["price"] < lower_limit) |
    (order_items["price"] > upper_limit)
]

print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)
print("Total Outliers:", len(outliers))
# Product Price Statistics

print("\nPRODUCT PRICE STATISTICS:")
print(order_items["price"].describe())

# Product Category Count

print("\nPRODUCT CATEGORY COUNT:")
print(products["product_category_name"].value_counts().head(10))

# Product Price Statistics

print("\nPRODUCT PRICE STATISTICS:")
print(order_items["price"].describe())

# Product Category Count

print("\nPRODUCT CATEGORY COUNT:")
print(products["product_category_name"].value_counts().head(10))
# Product Category Visualization

plt.figure(figsize=(12, 6))

products["product_category_name"].value_counts().head(10).plot(
    kind="bar",
    title="Top 10 Product Categories"
)

plt.xlabel("Product Category")
plt.ylabel("Number of Products")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Top 10 Product Categories - Horizontal Bar Chart

# Top 10 Product Categories - Horizontal Bar Chart

top_10_categories = products["product_category_name"].value_counts().head(10)

plt.figure(figsize=(10, 6))

plt.barh(
    top_10_categories.index,
    top_10_categories.values,
    color='skyblue'
)

plt.title('Top 10 Product Categories - Horizontal Bar Chart')
plt.xlabel('Number of Products')
plt.ylabel('Product Category')

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()

plt.title('Top 10 Product Categories - Horizontal Bar Chart')
plt.xlabel('Number of Products')
plt.ylabel('Product Category')

plt.gca().invert_yaxis()

plt.tight_layout()
plt.show()
# Product Price Distribution - Histogram

plt.figure(figsize=(10, 6))

plt.hist(order_items["price"], bins=30, color='orange', edgecolor='black')

plt.title('Product Price Distribution')
plt.xlabel('Product Price')
plt.ylabel('Frequency')

plt.tight_layout()
plt.show()
# Order Payment Type Analysis - Pie Chart
order_payments = pd.read_csv("olist_order_payments_dataset.csv")
payment_counts = order_payments["payment_type"].value_counts()

plt.figure(figsize=(8, 8))

plt.pie(
    payment_counts,
    labels=payment_counts.index,
    autopct='%1.1f%%',
    startangle=90
)

plt.title('Order Payment Type Distribution')

plt.tight_layout()
plt.show()
# Order Status Distribution

order_counts = orders["order_status"].value_counts()

plt.figure(figsize=(10, 6))
order_counts.plot(kind="bar", color="skyblue")

plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()
# Monthly Orders Analysis

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["month"] = orders["order_purchase_timestamp"].dt.to_period("M")

monthly_orders = orders["month"].value_counts().sort_index()

plt.figure(figsize=(12, 6))
monthly_orders.plot(kind="line", marker="o")

plt.title("Monthly Orders Trend")
plt.xlabel("Month")
plt.ylabel("Number of Orders")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Top 10 Product Categories

top_categories = products["product_category_name"].value_counts().head(10)

plt.figure(figsize=(12, 6))
top_categories.plot(kind="bar", color="orange")

plt.title("Top 10 Product Categories")
plt.xlabel("Product Category")
plt.ylabel("Number of Products")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Order Delivery Time Analysis

orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"]
)

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

delivery_days = (
    orders["order_delivered_customer_date"] -
    orders["order_purchase_timestamp"]
).dt.days.dropna()

plt.figure(figsize=(10, 6))
plt.hist(delivery_days, bins=30)

plt.title("Order Delivery Time Analysis")
plt.xlabel("Delivery Days")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.show()
# Customer Review Analysis

review_counts = reviews["review_score"].value_counts().sort_index()

plt.figure(figsize=(10, 6))
review_counts.plot(kind="bar", color="green")

plt.title("Customer Review Score Analysis")
plt.xlabel("Review Score")
plt.ylabel("Number of Reviews")
plt.tight_layout()
plt.show()

