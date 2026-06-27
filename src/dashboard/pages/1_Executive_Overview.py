import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Executive Overview",
    layout="wide"
)

st.title("Executive Overview")

products = pd.read_csv(
    "data/raw/products.csv"
)

optimized = pd.read_csv(
    "data/processed/optimized_prices_v2.csv"
)
print(products.columns.tolist())
print(optimized.columns.tolist())
# ======================
# KPI SECTION
# ======================

total_products = len(products)

avg_current_price = round(
    products["current_price"].mean(),
    2
)

avg_recommended_price = round(
    optimized["recommended_price"].mean(),
    2
)

total_expected_revenue = round(
    optimized["expected_revenue"].sum(),
    2
)

price_uplift = round(
    (
        avg_recommended_price
        - avg_current_price
    )
    /
    avg_current_price
    * 100,
    2
)

st.subheader("Business KPIs")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Products Optimized",
        f"{total_products:,}"
    )

with col2:
    st.metric(
        "Average Current Price",
        f"₹{avg_current_price:,.0f}"
    )

with col3:
    st.metric(
        "Average Recommended Price",
        f"₹{avg_recommended_price:,.0f}"
    )

with col4:
    st.metric(
        "Price Uplift %",
        f"{price_uplift}%"
    )

st.divider()

# ======================
# CATEGORY ANALYTICS
# ======================

st.subheader(
    "Category Revenue Opportunity"
)

category_df = (
    products[
        ["product_id", "category"]
    ]
    .merge(
        optimized,
        on="product_id"
    )
)

print(category_df.columns)

print(category_df.columns)

category_summary = (
    category_df
    .groupby("category_x")
    ["expected_revenue"]
    .sum()
    .reset_index()
    .sort_values(
        "expected_revenue",
        ascending=False
    )
)
category_summary = category_summary.rename(
    columns={
        "category_x": "category"
    }
)

st.dataframe(
    category_summary,
    use_container_width=True
)

st.divider()

# ======================
# TOP PRODUCTS
# ======================

st.subheader(
    "Top Revenue Opportunity Products"
)

top_products = (
    optimized
    .sort_values(
        "expected_revenue",
        ascending=False
    )
    .head(20)
)

st.dataframe(
    top_products,
    use_container_width=True
)

st.divider()

# ======================
# EXECUTIVE SUMMARY
# ======================

top_category = (
    category_summary
    .iloc[0]["category"]
)

top_revenue = (
    category_summary
    .iloc[0]["expected_revenue"]
)
st.subheader(
    "Executive Summary"
)

st.info(
    f"""
    Highest revenue opportunity category:
    {top_category}

    Expected revenue potential:
    ₹{top_revenue:,.0f}

    Total products analyzed:
    {total_products:,}
    """
)