import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from database import create_connection
import pandas as pd



def load_serum_data():

    conn = create_connection()

    query = """
    SELECT *
    FROM products
    WHERE category = 'Face Serum'
    """

    df = pd.read_sql_query(query, conn)

    conn.close()


    # Remove duplicate products
    df = df.drop_duplicates(
        subset=[
            "product_name",
            "brand"
        ],
        keep="first"
    )


    return df



def brand_analysis(df):

    print("\n========== BRAND MARKET RANKING ==========")


    brand = (
        df.groupby("brand")
        .agg(
            Products=("product_name","count"),
            Avg_Rating=("rating","mean"),
            Avg_Price=("price","mean"),
            Total_Reviews=("reviews","sum")
        )
        .reset_index()
    )


    brand["Market_Score"] = (
        (brand["Avg_Rating"] * 20)
        +
        (brand["Total_Reviews"] / 10000)
        +
        (brand["Products"] * 2)
    )


    brand = brand.sort_values(
        "Market_Score",
        ascending=False
    )


    print(
        brand.to_string(index=False)
    )




def top_products(df):

    print("\n========== TOP SERUM PRODUCTS ==========")


    df["Product_Score"] = (
        (df["rating"] * 20)
        +
        (df["reviews"] / 1000)
    )


    top = (
        df[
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
        .sort_values(
            "Product_Score",
            ascending=False
        )
        .head(10)
    )


    print(
        top.to_string(index=False)
    )




def ingredient_analysis(df):

    print("\n========== INGREDIENT ANALYSIS ==========")


    ingredients = {}


    for item in df["ingredients"].dropna():

        for ing in item.split(","):

            ing = ing.strip()


            if ing:

                ingredients[ing] = (
                    ingredients.get(ing,0)+1
                )


    result = pd.DataFrame(
        ingredients.items(),
        columns=[
            "Ingredient",
            "Product_Count"
        ]
    )


    result = result.sort_values(
        "Product_Count",
        ascending=False
    )


    print(
        result.to_string(index=False)
    )




def price_analysis(df):

    print("\n========== PRICE ANALYSIS ==========")


    print(
        {
            "Average Price":
            round(df["price"].mean(),2),

            "Maximum Price":
            df["price"].max(),

            "Minimum Price":
            df["price"].min(),

            "Median Price":
            df["price"].median()
        }
    )




def rating_analysis(df):

    print("\n========== RATING ANALYSIS ==========")


    print(
        {
            "Average Rating":
            round(df["rating"].mean(),2),

            "Highest Rating":
            df["rating"].max(),

            "Lowest Rating":
            df["rating"].min()
        }
    )





if __name__ == "__main__":


    print("""
====================================
INDIAN FACE SERUM MARKET ANALYSIS
====================================
""")


    df = load_serum_data()


    print(
        "Clean Serum Products:",
        len(df)
    )


    brand_analysis(df)

    top_products(df)

    ingredient_analysis(df)

    price_analysis(df)

    rating_analysis(df)