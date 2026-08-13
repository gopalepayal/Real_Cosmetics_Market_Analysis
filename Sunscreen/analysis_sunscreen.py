import sys
import os
import pandas as pd

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

from database import create_connection


def load_sunscreen():

    conn = create_connection()

    df = pd.read_sql(
        """
        SELECT *
        FROM products
        WHERE category='Sunscreen'
        """,
        conn
    )

    conn.close()

    return df


def clean_data(df):

    df = df.drop_duplicates()

    df["price"] = pd.to_numeric(df["price"])

    df["rating"] = pd.to_numeric(df["rating"])

    df["reviews"] = pd.to_numeric(df["reviews"])

    return df
# -----------------------------
# BRAND ANALYSIS
# -----------------------------

def brand_analysis(df):

    brand = df.groupby("brand").agg(

        Products=("product_name", "count"),
        Avg_Price=("price", "mean"),
        Avg_Rating=("rating", "mean"),
        Reviews=("reviews", "sum")

    ).reset_index()

    brand["Market_Score"] = (

        brand["Avg_Rating"] * 20 +

        brand["Reviews"] / 10000 +

        brand["Products"]

    )

    return brand.sort_values(
        "Market_Score",
        ascending=False
    )


# -----------------------------
# TOP PRODUCTS
# -----------------------------

def top_products(df):

    data = df.copy()

    data["Score"] = (

        data["rating"] * 20 +

        data["reviews"] / 1000

    )

    return data.sort_values(

        "Score",

        ascending=False

    ).head(10)


# -----------------------------
# INGREDIENT ANALYSIS
# -----------------------------

def ingredient_analysis(df):

    ingredients = [

        "Niacinamide",
        "Vitamin C",
        "Vitamin E",
        "Ceramide",
        "Hyaluronic Acid",
        "Aloe Vera",
        "Green Tea",
        "Glycerin",
        "Zinc Oxide",
        "Titanium Dioxide"

    ]

    result = []

    for i in ingredients:

        count = df["ingredients"].str.contains(

            i,

            case=False,

            na=False

        ).sum()

        result.append({

            "Ingredient": i,

            "Product_Count": count

        })

    return pd.DataFrame(result)
# -----------------------------
# SPF ANALYSIS
# -----------------------------

def spf_analysis(df):

    spf = []

    for p in df["product_name"]:

        name = str(p).upper()

        if "SPF 50" in name:
            spf.append("SPF 50")

        elif "SPF 40" in name:
            spf.append("SPF 40")

        elif "SPF 30" in name:
            spf.append("SPF 30")

        else:
            spf.append("Others")

    temp = df.copy()

    temp["SPF"] = spf

    return temp.groupby("SPF").size().reset_index(name="Products")


# -----------------------------
# PRICE ANALYSIS
# -----------------------------

def price_analysis(df):

    return {

        "Average Price": round(df["price"].mean(),2),

        "Minimum Price": df["price"].min(),

        "Maximum Price": df["price"].max()

    }


# -----------------------------
# RATING ANALYSIS
# -----------------------------

def rating_analysis(df):

    return {

        "Average Rating": round(df["rating"].mean(),2),

        "Highest Rating": df["rating"].max(),

        "Lowest Rating": df["rating"].min()

    }


# -----------------------------
# MARKET INSIGHTS
# -----------------------------

def market_insights(df):

    brand = brand_analysis(df)

    top = top_products(df)

    return {

        "Leader": brand.iloc[0]["brand"],

        "Top Product": top.iloc[0]["product_name"],

        "Brands": df["brand"].nunique(),

        "Products": len(df)

    }


# -----------------------------
# MAIN
# -----------------------------

if __name__ == "__main__":

    df = load_sunscreen()

    df = clean_data(df)

    print("\nBrand Analysis")
    print(brand_analysis(df))

    print("\nTop Products")
    print(top_products(df))

    print("\nIngredient Analysis")
    print(ingredient_analysis(df))

    print("\nSPF Analysis")
    print(spf_analysis(df))

    print("\nPrice Analysis")
    print(price_analysis(df))

    print("\nRating Analysis")
    print(rating_analysis(df))

    print("\nMarket Insights")
    print(market_insights(df))