import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

# =========================================================
# SETTINGS
# =========================================================

st.set_page_config(
    page_title="Hair Serum Market Analysis",
    page_icon="💇",
    layout="wide"
)

DB_NAME = "data/india_market.db"


# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_data():

    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        """
        SELECT
            product_id,
            product_name,
            brand,
            category,
            price,
            rating,
            reviews,
            ingredients,
            hair_type,
            gender,
            hair_concern,
            product_claim,
            official_link
        FROM products
        WHERE category = 'Hair Serum'
        """,
        conn
    )

    conn.close()

    return df


df = load_data()


# =========================================================
# TITLE
# =========================================================

st.title("💇 Hair Serum Market Analysis")

st.caption(
    "🇮🇳 Indian Market Intelligence — Selected Hair Serum Products"
)


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🔎 Filters")


# =========================================================
# BRAND FILTER
# =========================================================

brands = sorted(
    df["brand"].dropna().unique()
)

selected_brands = st.sidebar.multiselect(
    "🏢 Select Brand",
    brands,
    default=brands
)


# =========================================================
# HAIR TYPE FILTER
# =========================================================

hair_types = sorted(
    set(
        value.strip()
        for items in df["hair_type"].fillna("")
        for value in items.split(",")
        if value.strip()
    )
)

selected_hair_types = st.sidebar.multiselect(
    "💇 Select Hair Type",
    hair_types,
    default=hair_types
)


# =========================================================
# GENDER FILTER
# =========================================================

genders = sorted(
    set(
        value.strip()
        for items in df["gender"].fillna("")
        for value in items.split(",")
        if value.strip()
    )
)

selected_genders = st.sidebar.multiselect(
    "👥 Select Gender",
    genders,
    default=genders
)


# =========================================================
# HAIR CONCERN FILTER
# =========================================================

concerns = sorted(
    set(
        value.strip()
        for items in df["hair_concern"].fillna("")
        for value in items.split(",")
        if value.strip()
    )
)

selected_concerns = st.sidebar.multiselect(
    "🩹 Select Hair Concern",
    concerns,
    default=concerns
)


# =========================================================
# PRICE FILTER
# =========================================================

min_price = int(df["price"].min())
max_price = int(df["price"].max())

price_range = st.sidebar.slider(
    "💰 Price Range (₹)",
    min_price,
    max_price,
    (min_price, max_price)
)


# =========================================================
# APPLY FILTERS
# =========================================================

filtered_df = df[
    df["brand"].isin(selected_brands)
].copy()


if selected_hair_types:

    pattern = "|".join(
        selected_hair_types
    )

    filtered_df = filtered_df[
        filtered_df["hair_type"]
        .fillna("")
        .str.contains(
            pattern,
            case=False,
            regex=True
        )
    ]


if selected_genders:

    pattern = "|".join(
        selected_genders
    )

    filtered_df = filtered_df[
        filtered_df["gender"]
        .fillna("")
        .str.contains(
            pattern,
            case=False,
            regex=True
        )
    ]


if selected_concerns:

    pattern = "|".join(
        selected_concerns
    )

    filtered_df = filtered_df[
        filtered_df["hair_concern"]
        .fillna("")
        .str.contains(
            pattern,
            case=False,
            regex=True
        )
    ]


filtered_df = filtered_df[
    (filtered_df["price"] >= price_range[0])
    &
    (filtered_df["price"] <= price_range[1])
].copy()


# =========================================================
# KPI CARDS
# =========================================================

st.markdown("## 📌 Market Overview")

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        "Total Products",
        len(filtered_df)
    )


with col2:

    st.metric(
        "Brands Covered",
        filtered_df["brand"].nunique()
    )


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


with col4:

    if len(filtered_df) > 0:

        avg_rating = filtered_df["rating"].mean()

        st.metric(
            "Average Rating",
            f"{avg_rating:.2f}"
        )

    else:

        st.metric(
            "Average Rating",
            "0"
        )


# =========================================================
# MARKET LEADERS
# =========================================================

st.markdown("## 🏆 Market Leaders")

if len(filtered_df) > 0:

    leader1, leader2, leader3, leader4 = st.columns(4)


    # Highest Rated

    highest_rated = filtered_df.sort_values(
        ["rating", "reviews"],
        ascending=[False, False]
    ).iloc[0]

    with leader1:

        st.markdown("### ⭐ Highest Rated")

        st.write(
            highest_rated["product_name"]
        )

        st.caption(
            f"Rating: {highest_rated['rating']}"
        )


    # Most Reviewed

    most_reviewed = filtered_df.sort_values(
        "reviews",
        ascending=False
    ).iloc[0]

    with leader2:

        st.markdown("### 📈 Most Reviewed")

        st.write(
            most_reviewed["product_name"]
        )

        st.caption(
            f"{int(most_reviewed['reviews']):,} reviews"
        )


    # Most Products Brand

    top_brand = (
        filtered_df["brand"]
        .value_counts()
        .index[0]
    )

    with leader3:

        st.markdown("### 🏢 Portfolio Leader")

        st.write(
            top_brand
        )

        st.caption(
            f"{filtered_df['brand'].value_counts().iloc[0]} products"
        )


    # Best Rated Brand

    brand_rating = (
        filtered_df
        .groupby("brand")["rating"]
        .mean()
        .sort_values(
            ascending=False
        )
    )

    best_brand = brand_rating.index[0]

    with leader4:

        st.markdown("### 🌟 Best Avg Rating")

        st.write(
            best_brand
        )

        st.caption(
            f"Rating: {brand_rating.iloc[0]:.2f}"
        )


# =========================================================
# BRAND PERFORMANCE
# =========================================================

st.markdown("## 📊 Brand Performance")

if len(filtered_df) > 0:

    brand_df = (
        filtered_df
        .groupby("brand")
        .agg(
            Products=("product_name", "count"),
            Avg_Rating=("rating", "mean"),
            Total_Reviews=("reviews", "sum"),
            Avg_Price=("price", "mean")
        )
        .reset_index()
    )

    brand_df["Avg_Rating"] = brand_df[
        "Avg_Rating"
    ].round(2)

    brand_df["Avg_Price"] = brand_df[
        "Avg_Price"
    ].round(0)


    col1, col2 = st.columns(2)


    with col1:

        fig = px.bar(
            brand_df.sort_values(
                "Products",
                ascending=False
            ),
            x="brand",
            y="Products",
            title="Products by Brand"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


    with col2:

        fig = px.bar(
            brand_df.sort_values(
                "Total_Reviews",
                ascending=False
            ),
            x="brand",
            y="Total_Reviews",
            title="Consumer Reviews by Brand"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# =========================================================
# HAIR CONCERN ANALYSIS
# =========================================================

st.markdown("## 🩹 Hair Concern Analysis")

if len(filtered_df) > 0:

    concern_count = {}

    for items in filtered_df[
        "hair_concern"
    ].fillna(""):

        for concern in items.split(","):

            concern = concern.strip()

            if concern:

                concern_count[concern] = (
                    concern_count.get(
                        concern,
                        0
                    ) + 1
                )


    concern_df = pd.DataFrame(
        concern_count.items(),
        columns=[
            "Hair Concern",
            "Products"
        ]
    )

    concern_df = concern_df.sort_values(
        "Products",
        ascending=False
    )


    fig = px.bar(
        concern_df,
        x="Hair Concern",
        y="Products",
        title="Hair Concerns Covered by Products"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# HAIR TYPE ANALYSIS
# =========================================================

st.markdown("## 💇 Hair Type Analysis")

if len(filtered_df) > 0:

    hair_type_count = {}

    for items in filtered_df[
        "hair_type"
    ].fillna(""):

        for hair_type in items.split(","):

            hair_type = hair_type.strip()

            if hair_type:

                hair_type_count[hair_type] = (
                    hair_type_count.get(
                        hair_type,
                        0
                    ) + 1
                )


    hair_type_df = pd.DataFrame(
        hair_type_count.items(),
        columns=[
            "Hair Type",
            "Products"
        ]
    )

    hair_type_df = hair_type_df.sort_values(
        "Products",
        ascending=False
    )


    fig = px.bar(
        hair_type_df,
        x="Hair Type",
        y="Products",
        title="Hair Types Covered"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# INGREDIENT ANALYSIS
# =========================================================

st.markdown("## 🧪 Ingredient Trends")

if len(filtered_df) > 0:

    ingredient_count = {}

    for items in filtered_df[
        "ingredients"
    ].fillna(""):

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
            "Products"
        ]
    )

    ingredient_df = ingredient_df.sort_values(
        "Products",
        ascending=False
    ).head(10)


    fig = px.bar(
        ingredient_df,
        x="Ingredient",
        y="Products",
        title="Top 10 Most Used Ingredients"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# PRICE ANALYSIS
# =========================================================

st.markdown("## 💰 Price Analysis")

if len(filtered_df) > 0:

    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Lowest Price",
            f"₹{filtered_df['price'].min():,.0f}"
        )


    with col2:

        st.metric(
            "Highest Price",
            f"₹{filtered_df['price'].max():,.0f}"
        )


    with col3:

        st.metric(
            "Average Price",
            f"₹{filtered_df['price'].mean():,.0f}"
        )


    fig = px.histogram(
        filtered_df,
        x="price",
        nbins=10,
        title="Hair Serum Price Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# TOP PRODUCTS
# =========================================================

st.markdown("## 🏆 Top Hair Serums")

if len(filtered_df) > 0:

    filtered_df["Market Score"] = (
        filtered_df["rating"] * 20
        +
        filtered_df["reviews"] / 10000
    )


    top_products = (
        filtered_df
        .sort_values(
            "Market Score",
            ascending=False
        )
        .head(10)
    )


    display_df = top_products[
        [
            "product_name",
            "brand",
            "price",
            "rating",
            "reviews",
            "Market Score"
        ]
    ].copy()


    display_df.columns = [
        "Product",
        "Brand",
        "Price (₹)",
        "Rating",
        "Reviews",
        "Market Score"
    ]


    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# PRODUCT DETAILS
# =========================================================

st.markdown("## 🧴 Product Details")

if len(filtered_df) > 0:

    details = filtered_df[
        [
            "product_name",
            "brand",
            "price",
            "rating",
            "reviews",
            "hair_type",
            "gender",
            "hair_concern",
            "ingredients",
            "product_claim",
            "official_link"
        ]
    ].copy()


    details.columns = [
        "Product",
        "Brand",
        "Price (₹)",
        "Rating",
        "Reviews",
        "Hair Type",
        "Gender",
        "Hair Concern",
        "Ingredients",
        "Product Claim",
        "Official Link"
    ]


    st.dataframe(
        details,
        use_container_width=True,
        hide_index=True
    )

else:

    st.warning(
        "No products match the selected filters."
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "💇 Hair Serum Market Intelligence | "
    "Indian Market Analysis | 2026"
)