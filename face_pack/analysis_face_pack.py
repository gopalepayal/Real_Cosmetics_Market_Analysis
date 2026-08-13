import sqlite3
import os
import pandas as pd


# ================= DATABASE =================

DB_PATH = os.path.join(
    "..",
    "data",
    "india_market.db"
)


def load_face_pack():

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        """
        SELECT *
        FROM products
        WHERE category='Face Pack'
        """,
        conn
    )

    conn.close()

    return df



# ================= BRAND ANALYSIS =================

def brand_analysis(df):

    result = (
        df.groupby("brand")
        .agg(
            Products=("product_name","count"),
            Avg_Rating=("rating","mean"),
            Total_Reviews=("reviews","sum"),
            Average_Price=("price","mean")
        )
        .reset_index()
    )


    result["Market_Score"] = (
        result["Avg_Rating"]*20
        +
        result["Total_Reviews"]/10000
    )


    return result.sort_values(
        "Market_Score",
        ascending=False
    )



# ================= TOP PRODUCTS =================

def top_products(df):

    data = df.copy()


    data["Score"] = (
        data["rating"]*20
        +
        data["reviews"]/10000
    )


    return data.sort_values(
        "Score",
        ascending=False
    )



# ================= HERO INGREDIENT =================

def ingredient_analysis(df):


    common = [
        "Glycerin",
        "Aqua",
        "Water",
        "Fragrance",
        "Preservatives",
        "Cetyl Alcohol"
    ]


    ingredients = (
        df["ingredients"]
        .str.split(",")
        .explode()
        .str.strip()
    )


    ingredients = ingredients[
        ~ingredients.isin(common)
    ]


    result = (
        ingredients
        .value_counts()
        .reset_index()
    )


    result.columns=[
        "Ingredient",
        "Product_Count"
    ]


    return result



# ================= SKIN TYPE ANALYSIS =================

def skin_type_analysis(df):

    result = (
        df.groupby("skin_type")
        .agg(
            Products=("product_name","count"),
            Average_Rating=("rating","mean"),
            Total_Reviews=("reviews","sum")
        )
        .reset_index()
    )


    return result.sort_values(
        "Products",
        ascending=False
    )



# ================= PRICE =================

def price_analysis(df):

    return {

        "Average Price":
        round(df["price"].mean(),2),

        "Minimum Price":
        df["price"].min(),

        "Maximum Price":
        df["price"].max()

    }



# ================= RATING =================

def rating_analysis(df):

    return {

        "Average Rating":
        round(df["rating"].mean(),2),

        "Highest Rating":
        df["rating"].max(),

        "Lowest Rating":
        df["rating"].min()

    }



# ================= RUN =================

if __name__ == "__main__":


    df = load_face_pack()


    print("\nBrand Analysis")
    print(
        brand_analysis(df)
    )


    print("\nTop Products")
    print(
        top_products(df).head(10)
    )


    print("\nHero Ingredient Analysis")
    print(
        ingredient_analysis(df)
    )


    print("\nSkin Type Analysis")
    print(
        skin_type_analysis(df)
    )


    print("\nPrice Analysis")
    print(
        price_analysis(df)
    )


    print("\nRating Analysis")
    print(
        rating_analysis(df)
    )