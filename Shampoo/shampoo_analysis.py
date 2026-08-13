import sqlite3
import os
import pandas as pd
from collections import Counter


# =========================================================
# DATABASE
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

DB_PATH = os.path.join(
    BASE_DIR,
    "data",
    "india_market.db"
)


# =========================================================
# LOAD DATA
# =========================================================

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query(
    """
    SELECT *
    FROM products
    WHERE category = 'Shampoo'
    """,
    conn
)

conn.close()


# =========================================================
# CHECK DATA
# =========================================================

if df.empty:
    print("No Shampoo data found.")
    exit()


# Numeric columns

df["price"] = pd.to_numeric(
    df["price"],
    errors="coerce"
)

df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

df["reviews"] = pd.to_numeric(
    df["reviews"],
    errors="coerce"
)


# =========================================================
# BASIC ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("                 SHAMPOO MARKET ANALYSIS")
print("=" * 70)


total_products = len(df)

total_brands = (
    df["brand"]
    .nunique()
)


avg_price = df["price"].mean()

lowest_price = df["price"].min()

highest_price = df["price"].max()

avg_rating = df["rating"].mean()


print("\nTotal Products:", total_products)

print("Total Brands:", total_brands)

print(
    "Average Price: ₹",
    round(avg_price, 2)
)

print(
    "Lowest Price: ₹",
    round(lowest_price, 2)
)

print(
    "Highest Price: ₹",
    round(highest_price, 2)
)

print(
    "Average Rating:",
    round(avg_rating, 2)
)


# =========================================================
# TOP PRODUCTS
# =========================================================

print("\n" + "=" * 70)
print("TOP PRODUCTS")
print("=" * 70)


top_products = (
    df[
        [
            "product_name",
            "brand",
            "price",
            "rating",
            "reviews"
        ]
    ]
    .sort_values(
        ["rating", "reviews"],
        ascending=[False, False]
    )
)


print(
    top_products
    .head(10)
    .to_string(index=False)
)


# =========================================================
# MARKET SCORE
# =========================================================

df["market_score"] = (
    df["rating"] * 20
    + df["reviews"] / 10000
)


print("\n" + "=" * 70)
print("TOP PRODUCTS BY MARKET SCORE")
print("=" * 70)


market_score = (
    df[
        [
            "product_name",
            "brand",
            "price",
            "rating",
            "reviews",
            "market_score"
        ]
    ]
    .sort_values(
        "market_score",
        ascending=False
    )
)


print(
    market_score
    .head(10)
    .to_string(index=False)
)


# =========================================================
# BRAND ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("BRAND ANALYSIS")
print("=" * 70)


brand_analysis = (
    df
    .groupby("brand")
    .agg(
        Products=("product_name", "count"),
        Average_Rating=("rating", "mean"),
        Total_Reviews=("reviews", "sum"),
        Average_Price=("price", "mean")
    )
    .reset_index()
)


brand_analysis["Average_Rating"] = (
    brand_analysis["Average_Rating"]
    .round(2)
)

brand_analysis["Average_Price"] = (
    brand_analysis["Average_Price"]
    .round(0)
)


brand_analysis = brand_analysis.sort_values(
    "Total_Reviews",
    ascending=False
)


print(
    brand_analysis
    .to_string(index=False)
)


# =========================================================
# INGREDIENT ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("MOST USED INGREDIENTS")
print("=" * 70)


ingredient_counter = Counter()


for value in df["ingredients"].fillna(""):

    values = str(value).split(",")

    for ingredient in values:

        ingredient = ingredient.strip()

        if ingredient:
            ingredient_counter[ingredient] += 1


ingredient_data = (
    pd.DataFrame(
        ingredient_counter.items(),
        columns=[
            "Ingredient",
            "Product_Count"
        ]
    )
    .sort_values(
        "Product_Count",
        ascending=False
    )
)


print(
    ingredient_data
    .head(15)
    .to_string(index=False)
)


# =========================================================
# HAIR CONCERN ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("HAIR CONCERN ANALYSIS")
print("=" * 70)


concern_counter = Counter()


for value in df["hair_concern"].fillna(""):

    values = str(value).split(",")

    for concern in values:

        concern = concern.strip()

        if concern:
            concern_counter[concern] += 1


concern_data = (
    pd.DataFrame(
        concern_counter.items(),
        columns=[
            "Hair_Concern",
            "Product_Count"
        ]
    )
    .sort_values(
        "Product_Count",
        ascending=False
    )
)


print(
    concern_data
    .to_string(index=False)
)


# =========================================================
# HAIR TYPE ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("HAIR TYPE ANALYSIS")
print("=" * 70)


hair_type_counter = Counter()


for value in df["hair_type"].fillna(""):

    values = str(value).split(",")

    for hair_type in values:

        hair_type = hair_type.strip()

        if hair_type:
            hair_type_counter[hair_type] += 1


hair_type_data = (
    pd.DataFrame(
        hair_type_counter.items(),
        columns=[
            "Hair_Type",
            "Product_Count"
        ]
    )
    .sort_values(
        "Product_Count",
        ascending=False
    )
)


print(
    hair_type_data
    .to_string(index=False)
)


# =========================================================
# GENDER ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("GENDER ANALYSIS")
print("=" * 70)


gender_data = (
    df["gender"]
    .fillna("")
    .astype(str)
    .str.strip()
    .value_counts()
    .reset_index()
)


gender_data.columns = [
    "Gender",
    "Product_Count"
]


print(
    gender_data
    .to_string(index=False)
)


# =========================================================
# PRICE ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("PRICE ANALYSIS")
print("=" * 70)


price_analysis = pd.DataFrame(
    {
        "Metric": [
            "Lowest Price",
            "Highest Price",
            "Average Price"
        ],
        "Value": [
            f"₹{lowest_price:,.0f}",
            f"₹{highest_price:,.0f}",
            f"₹{avg_price:,.0f}"
        ]
    }
)


print(
    price_analysis
    .to_string(index=False)
)


# =========================================================
# MARKET LEADERS
# =========================================================

print("\n" + "=" * 70)
print("MARKET LEADERS")
print("=" * 70)


highest_rated = df.loc[
    df["rating"].idxmax()
]


most_reviewed = df.loc[
    df["reviews"].idxmax()
]


most_products_brand = (
    df["brand"]
    .value_counts()
    .idxmax()
)


best_rated_brand = (
    brand_analysis
    .sort_values(
        "Average_Rating",
        ascending=False
    )
    .iloc[0]
)


most_used_ingredient = (
    ingredient_data
    .iloc[0]
)


most_common_concern = (
    concern_data
    .iloc[0]
)


most_common_hair_type = (
    hair_type_data
    .iloc[0]
)


print(
    "🏆 Highest Rated Product:",
    highest_rated["product_name"],
    f"({highest_rated['rating']:.1f})"
)


print(
    "📈 Most Reviewed Product:",
    most_reviewed["product_name"],
    f"({int(most_reviewed['reviews']):,} reviews)"
)


print(
    "🏢 Brand With Most Products:",
    most_products_brand
)


print(
    "⭐ Best Average Rated Brand:",
    best_rated_brand["brand"],
    f"({best_rated_brand['Average_Rating']:.2f})"
)


print(
    "🧪 Most Used Ingredient:",
    most_used_ingredient["Ingredient"],
    f"({most_used_ingredient['Product_Count']} products)"
)


print(
    "🩹 Most Common Hair Concern:",
    most_common_concern["Hair_Concern"],
    f"({most_common_concern['Product_Count']} products)"
)


print(
    "💇 Most Common Hair Type:",
    most_common_hair_type["Hair_Type"],
    f"({most_common_hair_type['Product_Count']} products)"
)


print("\n" + "=" * 70)
print("ANALYSIS COMPLETED")
print("=" * 70)