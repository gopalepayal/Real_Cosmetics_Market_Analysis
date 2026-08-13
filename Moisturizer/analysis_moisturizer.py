import sqlite3
import pandas as pd


DB_PATH = "../data/india_market.db"


def load_moisturizer():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT *
    FROM products
    WHERE category='Moisturizer'
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df



# -------------------------------
# BRAND ANALYSIS
# -------------------------------

def brand_analysis(df):

    result = (
        df.groupby("brand")
        .agg(
            Products=("product_name","count"),
            Average_Rating=("rating","mean"),
            Reviews=("reviews","sum"),
            Average_Price=("price","mean")
        )
        .reset_index()
    )


    result["Market_Score"] = (
        result["Average_Rating"] * 20
        +
        (result["Reviews"] / 10000)
    )


    return result.sort_values(
        by="Market_Score",
        ascending=False
    )



# -------------------------------
# TOP PRODUCTS
# -------------------------------

def top_products(df):

    df = df.copy()


    df["Score"] = (
        df["rating"] * 20
        +
        (df["reviews"] / 10000)
    )


    return df.sort_values(
        by="Score",
        ascending=False
    ).head(10)



# -------------------------------
# HERO INGREDIENT ANALYSIS
# -------------------------------

def ingredient_analysis(df):


    exclude = [

        "Glycerin",
        "Water",
        "Aqua",
        "Fragrance"

    ]


    ingredients=[]


    for item in df["ingredients"]:

        if item:

            for ing in item.split(","):

                ing = ing.strip()


                if ing not in exclude:

                    ingredients.append(ing)



    result = (
        pd.Series(ingredients)
        .value_counts()
        .reset_index()
    )


    result.columns=[
        "Ingredient",
        "Product_Count"
    ]


    return result



# -------------------------------
# SKIN TYPE ANALYSIS
# -------------------------------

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
        by="Products",
        ascending=False
    )



# -------------------------------
# PRICE ANALYSIS
# -------------------------------

def price_analysis(df):


    return {

        "Average Price": round(
            df["price"].mean(),2
        ),

        "Minimum Price": df["price"].min(),

        "Maximum Price": df["price"].max()

    }



# -------------------------------
# RATING ANALYSIS
# -------------------------------

def rating_analysis(df):


    return {

        "Average Rating":
        round(df["rating"].mean(),2),


        "Highest Rating":
        df["rating"].max(),


        "Lowest Rating":
        df["rating"].min()

    }



# -------------------------------
# MARKET INSIGHTS
# -------------------------------

def market_insights(df):


    brand = (

        df.groupby("brand")
        ["reviews"]
        .sum()
        .sort_values(
            ascending=False
        )
        .index[0]

    )


    product = (

        df.sort_values(
            by="reviews",
            ascending=False
        )
        .iloc[0]["product_name"]

    )


    return {

        "Leader Brand":brand,

        "Top Product":product,

        "Total Brands":
        df["brand"].nunique(),

        "Total Products":
        len(df)

    }



# -------------------------------
# RUN TEST
# -------------------------------

if __name__=="__main__":


    df = load_moisturizer()


    print("\nBrand Analysis")
    print(
        brand_analysis(df)
    )


    print("\nTop Products")
    print(
        top_products(df)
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


    print("\nMarket Insights")
    print(
        market_insights(df)
    )