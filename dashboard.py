import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# =========================================================
# DATABASE
# =========================================================

DB_NAME = "data/india_market.db"

# =========================================================
# LOAD DATA
# =========================================================

def load_data():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        "SELECT * FROM products",
        conn
    )

    conn.close()

    return df


df = load_data()

# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="Indian Cosmetics Market Analysis",
    layout="wide"
)

# =========================================================
# TITLE
# =========================================================

st.title("🇮🇳 Indian Cosmetics Market Analysis")
st.caption("Indian Cosmetics Market Intelligence Dashboard")

# =========================================================
# SIDEBAR FILTERS
# =========================================================

st.sidebar.title("🔎 Filters")

# =========================================================
# CATEGORY
# =========================================================

categories = sorted(
    df["category"].dropna().unique()
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    ["All Categories"] + categories
)

# =========================================================
# CATEGORY FILTER
# =========================================================

if selected_category == "All Categories":

    category_df = df.copy()

else:

    category_df = df[
        df["category"] == selected_category
    ].copy()

# =========================================================
# BRAND
# =========================================================

brands = sorted(
    category_df["brand"].dropna().unique()
)

selected_brands = st.sidebar.multiselect(
    "Select Brand",
    options=brands,
    default=brands
)

# =========================================================
# BRAND FILTER
# =========================================================

filtered_df = category_df[
    category_df["brand"].isin(selected_brands)
].copy()

# =========================================================
# SKIN TYPE FILTER
# =========================================================

skin_types = sorted(
    set(
        value.strip()
        for items in filtered_df["skin_type"].fillna("")
        for value in items.split(",")
        if value.strip()
    )
)

selected_skin_types = st.sidebar.multiselect(
    "🧴 Select Skin Type",
    options=skin_types,
    default=skin_types
)

# =========================================================
# APPLY SKIN TYPE FILTER
# =========================================================

if selected_skin_types:

    type_pattern = "|".join(
        selected_skin_types
    )

    filtered_df = filtered_df[
        filtered_df["skin_type"]
        .fillna("")
        .str.contains(
            type_pattern,
            case=False,
            regex=True
        )
    ].copy()

else:

    filtered_df = filtered_df.iloc[0:0]

# =========================================================
# SKIN CONCERN FILTER
# =========================================================

concerns = sorted(
    set(
        value.strip()
        for items in filtered_df["skin_concern"].fillna("")
        for value in items.split(",")
        if value.strip()
    )
)

selected_concerns = st.sidebar.multiselect(
    "🩹 Select Skin Concern",
    options=concerns,
    default=concerns
)

# =========================================================
# APPLY SKIN CONCERN FILTER
# =========================================================

if selected_concerns:

    concern_pattern = "|".join(
        selected_concerns
    )

    filtered_df = filtered_df[
        filtered_df["skin_concern"]
        .fillna("")
        .str.contains(
            concern_pattern,
            case=False,
            regex=True
        )
    ].copy()

else:

    filtered_df = filtered_df.iloc[0:0]

# =========================================================
# KPI CARDS
# =========================================================

col1, col2, col3, col4 = st.columns(4)

# =========================================================
# TOTAL PRODUCTS
# =========================================================

with col1:

    st.metric(
        "Total Products",
        len(filtered_df)
    )

# =========================================================
# BRANDS
# =========================================================

with col2:

    st.metric(
        "Brands Covered",
        filtered_df["brand"].nunique()
    )

# =========================================================
# AVERAGE PRICE
# =========================================================

with col3:

    if len(filtered_df) > 0:

        avg_price = filtered_df["price"].mean()

        st.metric(
            "Average Price",
            f"₹{avg_price:,.0f}"
        )

    else:

        st.metric(
            "Average Price",
            "₹0"
        )

# =========================================================
# TOP BRAND
# =========================================================

with col4:

    if len(filtered_df) > 0:

        top_brand = (
            filtered_df["brand"]
            .value_counts()
            .index[0]
        )

    else:

        top_brand = "N/A"

    st.metric(
        "Top Brand",
        top_brand
    )

# =========================================================
# BRAND ANALYSIS
# =========================================================

st.header("📊 Brand Performance")

if len(filtered_df) > 0:

    brand_df = (
        filtered_df
        .groupby("brand")
        .agg(
            Products=("product_name", "count"),
            Reviews=("reviews", "sum"),
            Rating=("rating", "mean")
        )
        .reset_index()
    )

    brand_df["Rating"] = brand_df["Rating"].round(2)

    fig = px.bar(
        brand_df,
        x="brand",
        y="Reviews",
        title="Brand Popularity by Reviews"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "No products available for selected filters."
    )

# =========================================================
# INGREDIENT ANALYSIS
# =========================================================

st.header("🧪 Ingredient Trend")

if len(filtered_df) > 0:

    ingredient_count = {}

    for items in filtered_df["ingredients"].fillna(""):

        for ingredient in items.split(","):

            ingredient = ingredient.strip()

            if ingredient:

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
            "Product_Count"
        ]
    )

    ingredient_df = ingredient_df.sort_values(
        "Product_Count",
        ascending=False
    )

    fig2 = px.bar(
        ingredient_df.head(10),
        x="Ingredient",
        y="Product_Count",
        title="Most Used Ingredients"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

else:

    st.info(
        "No ingredient data available."
    )

# =========================================================
# TOP PRODUCTS
# =========================================================

st.header("🏆 Top Products")

if len(filtered_df) > 0:

    filtered_df["Score"] = (
        filtered_df["rating"] * 20
        +
        filtered_df["reviews"] / 10000
    )

    top_products = (
        filtered_df
        .sort_values(
            "Score",
            ascending=False
        )
        [
            [
                "product_name",
                "brand",
                "category",
                "rating",
                "reviews",
                "price"
            ]
        ]
        .head(10)
    )

    st.dataframe(
        top_products,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No products available."
    )

# =========================================================
# PRODUCT DETAILS
# =========================================================

st.header("🧴 Product Details")

if len(filtered_df) > 0:

    product_details = filtered_df[
        [
            "product_name",
            "brand",
            "category",
            "price",
            "rating",
            "reviews",
            "skin_type",
            "skin_concern",
            "ingredients",
            "product_claim",
            "official_link"
        ]
    ].copy()

    product_details.columns = [
        "Product",
        "Brand",
        "Category",
        "Price (₹)",
        "Rating",
        "Reviews",
        "Skin Type",
        "Skin Concern",
        "Ingredients",
        "Product Claim",
        "Official Link"
    ]

    st.dataframe(
        product_details,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No product details available for selected filters."
    )