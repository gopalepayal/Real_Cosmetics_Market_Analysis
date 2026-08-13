import sqlite3
import pandas as pd


DB_NAME = "data/india_market.db"


# -----------------------------
# DATABASE CONNECTION
# -----------------------------

def get_connection():
    return sqlite3.connect(DB_NAME)


# -----------------------------
# LOAD CATEGORY DATA
# -----------------------------

def load_category(category):

    conn = get_connection()

    query = """
    SELECT
        product_name,
        brand,
        category,
        price,
        rating,
        reviews,
        ingredients,
        skin_type,
        product_claim,
        official_link,
        website
    FROM products
    WHERE category = ?
    """

    df = pd.read_sql(query, conn, params=(category,))

    conn.close()

    return df


# -----------------------------
# BRAND RANKING
# -----------------------------

def brand_market_ranking(df):

    brand = (
        df.groupby("brand")
        .agg(
            Products=("product_name", "count"),
            Avg_Rating=("rating", "mean"),
            Avg_Price=("price", "mean"),
            Total_Reviews=("reviews", "sum")
        )
        .reset_index()
    )

    ingredient_diversity = []

    for b in brand["brand"]:

        temp = df[df["brand"] == b]

        ingredients = []

        for item in temp["ingredients"]:

            if pd.isna(item):
                continue

            for ing in item.split(","):

                ingredients.append(
                    ing.strip().lower()
                )

        ingredient_diversity.append(
            len(set(ingredients))
        )

    brand["Ingredient_Diversity"] = ingredient_diversity

    brand["Market_Score"] = (
        brand["Avg_Rating"] * 20
        + brand["Products"] * 5
        + brand["Ingredient_Diversity"] * 3
        + brand["Total_Reviews"] / 1000
    )

    brand = brand.sort_values(
        "Market_Score",
        ascending=False
    )

    return brand


# -----------------------------
# PRODUCT RANKING
# -----------------------------

def top_products(df):

    product = df.copy()

    ingredient_count = []

    for item in product["ingredients"]:

        if pd.isna(item):

            ingredient_count.append(0)

        else:

            ingredient_count.append(
                len(item.split(","))
            )

    product["Ingredient_Count"] = ingredient_count

    product["Product_Score"] = (
        product["rating"] * 20
        + product["reviews"] / 1000
        + product["Ingredient_Count"] * 2
    )

    product = product.sort_values(
        "Product_Score",
        ascending=False
    )

    return product[
        [
            "product_name",
            "brand",
            "rating",
            "reviews",
            "price",
            "Product_Score",
            "website"
        ]
    ]
# -----------------------------
# INGREDIENT ANALYSIS
# -----------------------------

def ingredient_analysis(df):

    ingredients = []

    for item in df["ingredients"]:

        if pd.isna(item):
            continue

        for ing in item.split(","):

            ing = ing.strip().title()

            if ing != "":
                ingredients.append(ing)

    ingredient_df = (
        pd.DataFrame({"Ingredient": ingredients})
        .value_counts()
        .reset_index(name="Product_Count")
        .sort_values("Product_Count", ascending=False)
    )

    return ingredient_df


# -----------------------------
# PRICE ANALYSIS
# -----------------------------

def price_analysis(df):

    return {

        "Average Price": round(df["price"].mean(), 2),

        "Maximum Price": round(df["price"].max(), 2),

        "Minimum Price": round(df["price"].min(), 2),

        "Median Price": round(df["price"].median(), 2)

    }


# -----------------------------
# RATING ANALYSIS
# -----------------------------

def rating_analysis(df):

    return {

        "Average Rating": round(df["rating"].mean(), 2),

        "Highest Rating": round(df["rating"].max(), 2),

        "Lowest Rating": round(df["rating"].min(), 2)

    }


# -----------------------------
# SEARCH PRODUCT
# -----------------------------

def search_product(keyword):

    conn = get_connection()

    query = """

    SELECT
        product_name,
        brand,
        category,
        price,
        rating,
        reviews,
        ingredients,
        skin_type,
        product_claim,
        website

    FROM products

    WHERE

    product_name LIKE ?
    OR brand LIKE ?
    OR ingredients LIKE ?

    """

    search = "%" + keyword + "%"

    result = pd.read_sql(

        query,

        conn,

        params=(search, search, search)

    )

    conn.close()

    return result


# -----------------------------
# OFFICIAL WEBSITE
# -----------------------------

def official_websites(df):

    return df[
        [

            "product_name",

            "brand",

            "website"

        ]

    ].sort_values("brand")


# -----------------------------
# TOP INGREDIENT CATEGORY
# -----------------------------

def ingredient_category_analysis(df):

    acne = [

        "Salicylic Acid",

        "Lha",

        "Tea Tree",

        "Zinc Pca"

    ]

    brightening = [

        "Vitamin C",

        "Niacinamide",

        "Alpha Arbutin",

        "Kojic Acid"

    ]

    hydration = [

        "Hyaluronic Acid",

        "Ceramide",

        "Ceramides",

        "Panthenol"

    ]

    ingredient_table = ingredient_analysis(df)

    ingredient_table["Ingredient"] = (
        ingredient_table["Ingredient"]
        .str.title()
    )

    print("\n========== INGREDIENT CATEGORY ANALYSIS ==========")

    print("\nAcne & Oil Control")

    print(
        ingredient_table[
            ingredient_table["Ingredient"].isin(acne)
        ]
    )

    print("\nBrightening")

    print(
        ingredient_table[
            ingredient_table["Ingredient"].isin(brightening)
        ]
    )

    print("\nHydration & Barrier")

    print(
        ingredient_table[
            ingredient_table["Ingredient"].isin(hydration)
        ]
    )
    # -----------------------------
# DISPLAY ANALYSIS
# -----------------------------

def run_analysis(category):

    df = load_category(category)

    if df.empty:
        print(f"\nNo products found for category: {category}")
        return

    print("\n" + "=" * 60)
    print(f"{category.upper()} MARKET ANALYSIS")
    print("=" * 60)

    print("\n========== BRAND MARKET RANKING ==========")
    print(
        brand_market_ranking(df).to_string(index=False)
    )

    print("\n========== TOP PRODUCTS ==========")
    print(
        top_products(df)
        .head(10)
        .to_string(index=False)
    )

    print("\n========== INGREDIENT PRESENCE ==========")
    print(
        ingredient_analysis(df)
        .to_string(index=False)
    )

    print("\n========== PRICE ANALYSIS ==========")

    for k, v in price_analysis(df).items():
        print(f"{k}: {v}")

    print("\n========== RATING ANALYSIS ==========")

    for k, v in rating_analysis(df).items():
        print(f"{k}: {v}")

    ingredient_category_analysis(df)

    print("\n========== OFFICIAL WEBSITES ==========")

    print(
        official_websites(df)
        .head(15)
        .to_string(index=False)
    )


# -----------------------------
# MAIN
# -----------------------------

if __name__ == "__main__":

    print("\nIndian Cosmetics Market Intelligence")
    print("-----------------------------------")
    print("1. Face Wash")
    print("2. Face Serum")

    choice = input("\nSelect Category (1/2): ")

    if choice == "1":

        run_analysis("Face Wash")

    elif choice == "2":

        run_analysis("Face Serum")

    else:

        print("Invalid Choice")