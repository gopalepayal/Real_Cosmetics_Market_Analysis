import plotly.express as px


def brand_chart(df):

    brand = (
        df.groupby("brand")
        .size()
        .reset_index(name="Products")
        .sort_values(
            "Products",
            ascending=False
        )
    )

    fig = px.bar(
        brand,
        x="brand",
        y="Products",
        title="Top Serum Brands"
    )

    return fig



def ingredient_chart(df):

    ingredients = {}

    for item in df["ingredients"].dropna():

        for ing in item.split(","):

            ing = ing.strip()

            ingredients[ing] = (
                ingredients.get(ing,0)+1
            )


    data = (
        list(ingredients.items())
    )


    ingredient_df = (
        __import__("pandas")
        .DataFrame(
            data,
            columns=[
                "Ingredient",
                "Count"
            ]
        )
        .sort_values(
            "Count",
            ascending=False
        )
        .head(10)
    )


    fig = px.bar(
        ingredient_df,
        x="Ingredient",
        y="Count",
        title="Popular Serum Ingredients"
    )

    return fig



def rating_chart(df):

    fig = px.histogram(
        df,
        x="rating",
        title="Serum Rating Distribution"
    )

    return fig