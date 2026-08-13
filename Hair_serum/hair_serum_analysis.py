import sqlite3
import pandas as pd

DB_NAME = "data/india_market.db"
CATEGORY = "Hair Serum"


# =========================================================
# LOAD DATA
# =========================================================

def load_data():
    conn = sqlite3.connect(DB_NAME)

    df = pd.read_sql_query(
        """
        SELECT
            product_id,
            product_name,
            brand,
            price,
            rating,
            reviews,
            ingredients,
            hair_type,
            gender,
            hair_concern,
            product_claim
        FROM products
        WHERE category = ?
        """,
        conn,
        params=(CATEGORY,)
    )

    conn.close()
    return df


df = load_data()


# =========================================================
# BASIC SUMMARY
# =========================================================

print("\n" + "=" * 70)
print("💇 HAIR SERUM - INDIAN MARKET ANALYSIS")
print("=" * 70)

print("\nTotal Products:", len(df))
print("Total Brands:", df["brand"].nunique())

print(
    "Average Price: ₹",
    round(df["price"].mean(), 2)
)

print(
    "Lowest Price: ₹",
    df["price"].min()
)

print(
    "Highest Price: ₹",
    df["price"].max()
)

print(
    "Average Rating:",
    round(df["rating"].mean(), 2)
)


# =========================================================
# TOP RATED PRODUCTS
# =========================================================

print("\n" + "=" * 70)
print("⭐ TOP RATED PRODUCTS")
print("=" * 70)

top_rated = df.sort_values(
    ["rating", "reviews"],
    ascending=[False, False]
)[
    [
        "product_name",
        "brand",
        "price",
        "rating",
        "reviews"
    ]
].head(10)

print(top_rated.to_string(index=False))


# =========================================================
# MARKET SCORE
# =========================================================

df["market_score"] = (
    df["rating"] * 20
    + df["reviews"] / 10000
)

print("\n" + "=" * 70)
print("🏆 TOP PRODUCTS BY MARKET SCORE")
print("=" * 70)

top_products = df.sort_values(
    "market_score",
    ascending=False
)[
    [
        "product_name",
        "brand",
        "price",
        "rating",
        "reviews",
        "market_score"
    ]
].head(10)

print(top_products.to_string(index=False))


# =========================================================
# BRAND ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("🏢 BRAND ANALYSIS")
print("=" * 70)

brand_analysis = (
    df.groupby("brand")
    .agg(
        Products=("product_name", "count"),
        Average_Rating=("rating", "mean"),
        Total_Reviews=("reviews", "sum"),
        Average_Price=("price", "mean")
    )
    .reset_index()
)

brand_analysis["Average_Rating"] = (
    brand_analysis["Average_Rating"].round(2)
)

brand_analysis["Average_Price"] = (
    brand_analysis["Average_Price"].round(0)
)

brand_analysis = brand_analysis.sort_values(
    "Total_Reviews",
    ascending=False
)

print(
    brand_analysis.to_string(index=False)
)


# =========================================================
# MOST USED INGREDIENTS
# =========================================================

print("\n" + "=" * 70)
print("🧪 MOST USED INGREDIENTS")
print("=" * 70)

ingredient_count = {}

for items in df["ingredients"].fillna(""):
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

print(
    ingredient_df.to_string(index=False)
)


# =========================================================
# HAIR CONCERN ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("🩹 HAIR CONCERN ANALYSIS")
print("=" * 70)

concern_count = {}

for items in df["hair_concern"].fillna(""):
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
        "Hair_Concern",
        "Product_Count"
    ]
)

concern_df = concern_df.sort_values(
    "Product_Count",
    ascending=False
)

print(
    concern_df.to_string(index=False)
)


# =========================================================
# HAIR TYPE ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("💇 HAIR TYPE ANALYSIS")
print("=" * 70)

hair_type_count = {}

for items in df["hair_type"].fillna(""):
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
        "Hair_Type",
        "Product_Count"
    ]
)

hair_type_df = hair_type_df.sort_values(
    "Product_Count",
    ascending=False
)

print(
    hair_type_df.to_string(index=False)
)


# =========================================================
# GENDER ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("👥 GENDER ANALYSIS")
print("=" * 70)

gender_count = {}

for items in df["gender"].fillna(""):
    for gender in items.split(","):

        gender = gender.strip()

        if gender:
            gender_count[gender] = (
                gender_count.get(
                    gender,
                    0
                ) + 1
            )

gender_df = pd.DataFrame(
    gender_count.items(),
    columns=[
        "Gender",
        "Product_Count"
    ]
)

print(
    gender_df.to_string(index=False)
)


# =========================================================
# PRICE ANALYSIS
# =========================================================

print("\n" + "=" * 70)
print("💰 PRICE ANALYSIS")
print("=" * 70)

price_analysis = pd.DataFrame(
    {
        "Metric": [
            "Lowest Price",
            "Highest Price",
            "Average Price"
        ],
        "Value": [
            f"₹{df['price'].min():,.0f}",
            f"₹{df['price'].max():,.0f}",
            f"₹{df['price'].mean():,.0f}"
        ]
    }
)

print(
    price_analysis.to_string(index=False)
)


# =========================================================
# PRODUCT DETAILS
# =========================================================

print("\n" + "=" * 70)
print("📋 PRODUCT DETAILS")
print("=" * 70)

product_details = df[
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
        "product_claim"
    ]
].copy()

print(
    product_details.to_string(index=False)
)


# =========================================================
# FINAL INSIGHTS
# =========================================================

print("\n" + "=" * 70)
print("💡 FINAL MARKET INSIGHTS")
print("=" * 70)

highest_rated = df.sort_values(
    ["rating", "reviews"],
    ascending=[False, False]
).iloc[0]

most_reviewed = df.sort_values(
    "reviews",
    ascending=False
).iloc[0]

most_products_brand = (
    df["brand"]
    .value_counts()
    .index[0]
)

best_avg_rating_brand = (
    brand_analysis
    .sort_values(
        "Average_Rating",
        ascending=False
    )
    .iloc[0]
)

most_common_ingredient = (
    ingredient_df.iloc[0]
)

most_common_concern = (
    concern_df.iloc[0]
)

most_common_hair_type = (
    hair_type_df.iloc[0]
)

print(
    f"\n🏆 Highest Rated Product:"
    f" {highest_rated['product_name']}"
    f" ({highest_rated['rating']})"
)

print(
    f"\n📈 Most Reviewed Product:"
    f" {most_reviewed['product_name']}"
    f" ({int(most_reviewed['reviews']):,} reviews)"
)

print(
    f"\n🏢 Brand With Most Products:"
    f" {most_products_brand}"
)

print(
    f"\n⭐ Best Average Rated Brand:"
    f" {best_avg_rating_brand['brand']}"
    f" ({best_avg_rating_brand['Average_Rating']})"
)

print(
    f"\n🧪 Most Used Ingredient:"
    f" {most_common_ingredient['Ingredient']}"
    f" ({int(most_common_ingredient['Product_Count'])} products)"
)

print(
    f"\n🩹 Most Common Hair Concern:"
    f" {most_common_concern['Hair_Concern']}"
    f" ({int(most_common_concern['Product_Count'])} products)"
)

print(
    f"\n💇 Most Common Hair Type:"
    f" {most_common_hair_type['Hair_Type']}"
    f" ({int(most_common_hair_type['Product_Count'])} products)"
)

print("\n" + "=" * 70)
print("✅ HAIR SERUM ANALYSIS COMPLETED")
print("=" * 70)