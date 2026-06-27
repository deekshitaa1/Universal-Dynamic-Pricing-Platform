import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Enterprise Dynamic Pricing Platform",
    layout="wide"
)

# =========================
# LOAD DATA
# =========================

products = pd.read_csv(
    "data/raw/products.csv"
)

optimized = pd.read_csv(
    "data/processed/optimized_prices_v2.csv"
)

inventory = pd.read_csv(
    "data/raw/inventory.csv"
)

competitors = pd.read_csv(
    "data/raw/competitor_prices.csv"
)

# =========================
# KPI CALCULATIONS
# =========================

total_products = len(products)

avg_current_price = round(
    products["current_price"].mean(),
    2
)

avg_recommended_price = round(
    optimized["recommended_price"].mean(),
    2
)

total_revenue = round(
    optimized["expected_revenue"].sum(),
    2
)

# =========================
# HEADER
# =========================

st.title(
    "Enterprise Dynamic Pricing Platform"
)

st.markdown(
    "Revenue Optimization • Demand Forecasting • Pricing Intelligence"
)

# =========================
# KPI CARDS
# =========================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Products",
        f"{total_products:,}"
    )

with col2:
    st.metric(
        "Avg Current Price",
        f"₹{avg_current_price:,.0f}"
    )

with col3:
    st.metric(
        "Avg Recommended Price",
        f"₹{avg_recommended_price:,.0f}"
    )

with col4:
    st.metric(
        "Expected Revenue",
        f"₹{total_revenue:,.0f}"
    )

st.divider()

# =========================
# PRODUCT INTELLIGENCE
# =========================

st.header("Product Pricing Intelligence")

product_id = st.number_input(
    "Enter Product ID",
    min_value=1,
    step=1
)

if st.button("Analyze Product"):

    product = products[
        products["product_id"] == product_id
    ]

    optimized_row = optimized[
        optimized["product_id"] == product_id
    ]

    inventory_row = inventory[
        inventory["product_id"] == product_id
    ]

    competitor_row = competitors[
        competitors["product_id"] == product_id
    ]

    if len(product) > 0:

        current_price = float(
            product.iloc[0]["current_price"]
        )

        recommended_price = float(
            optimized_row.iloc[0]["recommended_price"]
        )

        competitor_price = float(
            competitor_row.iloc[0]["competitor_price"]
        )

        inventory_level = int(
            inventory_row.iloc[0]["stock_level"]
        )

        expected_revenue = float(
            optimized_row.iloc[0]["expected_revenue"]
        )

        category = product.iloc[0]["category"]

        st.subheader(
            f"Product {product_id} Analysis"
        )

        a, b, c, d = st.columns(4)

        with a:
            st.metric(
                "Current Price",
                f"₹{current_price:,.2f}"
            )

        with b:
            st.metric(
                "Recommended Price",
                f"₹{recommended_price:,.2f}"
            )

        with c:
            st.metric(
                "Competitor Price",
                f"₹{competitor_price:,.2f}"
            )

        with d:
            st.metric(
                "Inventory",
                inventory_level
            )

        st.write(
            "Category:",
            category
        )

        st.write(
            "Expected Revenue:",
            f"₹{expected_revenue:,.2f}"
        )

        price_gap = (
            current_price
            - competitor_price
        )

        st.subheader(
            "Competitive Position"
        )

        if price_gap > 0:

            st.error(
                f"Our price is ₹{abs(price_gap):,.2f} ABOVE competitor."
            )

        else:

            st.success(
                f"Our price is ₹{abs(price_gap):,.2f} BELOW competitor."
            )

        st.subheader(
            "Inventory Risk"
        )

        if inventory_level < 100:

            st.error(
                "HIGH STOCKOUT RISK"
            )

        elif inventory_level < 500:

            st.warning(
                "MEDIUM STOCKOUT RISK"
            )

        else:

            st.success(
                "LOW STOCKOUT RISK"
            )