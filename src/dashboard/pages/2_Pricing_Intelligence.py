import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Pricing Intelligence",
    layout="wide"
)

st.title("Pricing Intelligence")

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

product_id = st.sidebar.selectbox(
    "Select Product ID",
    products["product_id"]
)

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

current_price = float(
    product.iloc[0]["current_price"]
)

recommended_price = float(
    optimized_row.iloc[0]["recommended_price"]
)

competitor_price = float(
    competitor_row.iloc[0]["competitor_price"]
)

expected_revenue = float(
    optimized_row.iloc[0]["expected_revenue"]
)

inventory_level = int(
    inventory_row.iloc[0]["stock_level"]
)

category = product.iloc[0]["category"]

st.subheader(
    f"Product {product_id}"
)

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Current Price",
    f"₹{current_price:,.0f}"
)

c2.metric(
    "Recommended Price",
    f"₹{recommended_price:,.0f}"
)

c3.metric(
    "Competitor Price",
    f"₹{competitor_price:,.0f}"
)

c4.metric(
    "Inventory",
    f"{inventory_level:,}"
)

st.divider()

left, right = st.columns(2)

with left:

    st.subheader(
        "Price Comparison"
    )

    comparison_df = pd.DataFrame({
        "Type": [
            "Current",
            "Recommended",
            "Competitor"
        ],
        "Price": [
            current_price,
            recommended_price,
            competitor_price
        ]
    })

    fig = px.bar(
        comparison_df,
        x="Type",
        y="Price",
        title="Price Benchmark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    st.subheader(
        "Business Impact"
    )

    price_change_pct = round(
        (
            recommended_price
            - current_price
        )
        /
        current_price
        * 100,
        2
    )

    st.metric(
        "Price Change %",
        f"{price_change_pct}%"
    )

    st.metric(
        "Expected Revenue",
        f"₹{expected_revenue:,.0f}"
    )

    st.metric(
        "Category",
        category
    )

st.divider()

st.subheader(
    "Pricing Recommendation"
)

if recommended_price > current_price:

    st.success(
        f"""
Increase price from
₹{current_price:,.0f}
to
₹{recommended_price:,.0f}

Expected Revenue:
₹{expected_revenue:,.0f}
"""
    )

else:

    st.warning(
        f"""
Reduce price from
₹{current_price:,.0f}
to
₹{recommended_price:,.0f}
"""
    )

st.divider()

st.subheader(
    "Inventory Assessment"
)

if inventory_level < 100:

    st.error(
        "High Stockout Risk"
    )

elif inventory_level < 500:

    st.warning(
        "Moderate Stockout Risk"
    )

else:

    st.success(
        "Healthy Inventory Position"
    )