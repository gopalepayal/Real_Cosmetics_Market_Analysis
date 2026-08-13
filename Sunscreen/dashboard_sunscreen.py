import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3
import os


# -----------------------------
# Database Connection
# -----------------------------

def create_connection():

    db_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "data",
        "india_market.db"
    )

    return sqlite3.connect(db_path)



# -----------------------------
# Load Sunscreen Data
# -----------------------------

def load_sunscreen():

    conn = create_connection()

    query = """
    SELECT *
    FROM products
    WHERE category='Sunscreen'
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df



# -----------------------------
# Page Setup
# -----------------------------

st.set_page_config(
    page_title="Sunscreen Market Dashboard",
    layout="wide"
)


st.title("☀️ Sunscreen Market Intelligence Dashboard")



# -----------------------------
# Load Data
# -----------------------------

df = load_sunscreen()


if df.empty:

    st.warning("No Sunscreen Data Found")

    st.stop()



# -----------------------------
# Sidebar Filters
# -----------------------------

st.sidebar.title("Filters")


brand_filter = st.sidebar.multiselect(
    "Brand",
    sorted(df["brand"].dropna().unique())
)


skin_filter = st.sidebar.multiselect(
    "Skin Type",
    sorted(df["skin_type"].dropna().unique())
)


search = st.sidebar.text_input(
    "Search Product"
)



filtered = df.copy()



if brand_filter:

    filtered = filtered[
        filtered["brand"].isin(brand_filter)
    ]


if skin_filter:

    filtered = filtered[
        filtered["skin_type"].isin(skin_filter)
    ]


if search:

    filtered = filtered[
        filtered["product_name"]
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]



# -----------------------------
# KPI Cards
# -----------------------------

c1, c2, c3, c4 = st.columns(4)


with c1:

    st.metric(
        "Total Products",
        len(filtered)
    )


with c2:

    st.metric(
        "Brands",
        filtered["brand"].nunique()
    )


with c3:

    st.metric(
        "Average Rating",
        round(
            filtered["rating"].mean(),
            2
        )
    )


with c4:

    st.metric(
        "Average Price ₹",
        round(
            filtered["price"].mean(),
            0
        )
    )



st.divider()



# -----------------------------
# Brand Analysis
# -----------------------------

st.subheader("🏆 Brand Performance")


brand_data = (
    filtered
    .groupby("brand")
    .agg(
        Products=("product_id","count"),
        Reviews=("reviews","sum")
    )
    .reset_index()
    .sort_values(
        "Reviews",
        ascending=False
    )
)



fig1 = px.bar(
    brand_data,
    x="brand",
    y="Reviews",
    title="Brand Popularity by Reviews"
)


st.plotly_chart(
    fig1,
    use_container_width=True
)



# -----------------------------
# Top Products
# -----------------------------

st.subheader("🔥 Top Selling Sunscreens")


top = (
    filtered
    .sort_values(
        "reviews",
        ascending=False
    )
    .head(10)
)



fig2 = px.bar(
    top,
    x="product_name",
    y="reviews",
    title="Top Products"
)


st.plotly_chart(
    fig2,
    use_container_width=True
)



# -----------------------------
# Ingredient Analysis
# -----------------------------

st.subheader("🧪 Ingredient Analysis")


ingredient_count = {}


for item in filtered["ingredients"].dropna():

    for ingredient in item.split(","):

        ingredient = ingredient.strip()

        ingredient_count[ingredient] = (
            ingredient_count.get(
                ingredient,
                0
            ) + 1
        )


ingredient_df = pd.DataFrame(
    ingredient_count.items(),
    columns=[
        "Ingredient",
        "Count"
    ]
)


ingredient_df = ingredient_df.sort_values(
    "Count",
    ascending=False
)



fig3 = px.bar(
    ingredient_df.head(10),
    x="Ingredient",
    y="Count",
    title="Most Used Ingredients"
)


st.plotly_chart(
    fig3,
    use_container_width=True
)



# -----------------------------
# Price Analysis
# -----------------------------

st.subheader("💰 Price Analysis")


fig4 = px.histogram(
    filtered,
    x="price",
    title="Price Distribution"
)


st.plotly_chart(
    fig4,
    use_container_width=True
)



# -----------------------------
# Product Table
# -----------------------------

st.subheader("📋 Product Details")


st.dataframe(
    filtered[
        [
            "product_name",
            "brand",
            "price",
            "rating",
            "reviews",
            "ingredients",
            "skin_type"
        ]
    ],
    use_container_width=True
)