import streamlit as st
import pandas as pd
import sqlite3


from analysis_moisturizer import (
    brand_analysis,
    top_products,
    ingredient_analysis,
    price_analysis,
    rating_analysis
)


# ---------------- DATABASE ----------------

def load_moisturizer():

    conn = sqlite3.connect("../data/india_market.db")

    query = """
    SELECT *
    FROM products
    WHERE category='Moisturizer'
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df



# ---------------- PAGE ----------------

st.set_page_config(
    page_title="Moisturizer Market Analysis",
    layout="wide"
)


st.title("🧴 Moisturizer Market Intelligence Dashboard")



# ---------------- DATA ----------------

df = load_moisturizer()


if df.empty:
    st.error("No Moisturizer Data Found")
    st.stop()



# ---------------- KPI ----------------

c1,c2,c3,c4 = st.columns(4)


c1.metric(
    "Total Products",
    len(df)
)


c2.metric(
    "Brands",
    df["brand"].nunique()
)


c3.metric(
    "Average Rating",
    round(df["rating"].mean(),2)
)


c4.metric(
    "Average Price",
    "₹"+str(round(df["price"].mean()))
)




# ---------------- BRAND ----------------

st.header("🏆 Brand Performance")


brand_df = brand_analysis(df)


st.dataframe(
    brand_df,
    use_container_width=True
)




# ---------------- TOP PRODUCTS ----------------

st.header("🔥 Top Moisturizer Products")


top_df = top_products(df)


st.dataframe(
    top_df,
    use_container_width=True
)




# ---------------- INGREDIENT ----------------

st.header("🌿 Hero Ingredient Analysis")


ingredient_df = ingredient_analysis(df)


st.bar_chart(
    ingredient_df.set_index("Ingredient")
)




# ---------------- PRICE ----------------

st.header("💰 Price Analysis")


st.write(
    price_analysis(df)
)




# ---------------- RATING ----------------

st.header("⭐ Rating Analysis")


st.write(
    rating_analysis(df)
)




# ---------------- SKIN TYPE SEARCH ----------------

st.header("🔎 Search By Skin Type")


skin = st.selectbox(
    "Select Skin Type",
    [
        "All Skin",
        "Dry Skin",
        "Oily Skin",
        "Sensitive Skin",
        "Normal Skin",
        "Combination Skin"
    ]
)



if skin == "All Skin":

    filtered_df = df

else:

    filtered_df = df[
        df["skin_type"] == skin
    ]



st.subheader(
    f"{skin} Moisturizers"
)



# ---------------- PRODUCT CARDS ----------------


for _,row in filtered_df.iterrows():


    st.markdown("---")


    st.subheader(
        row["product_name"]
    )


    col1,col2 = st.columns(2)


    with col1:

        st.write(
            "🏷 Brand:",
            row["brand"]
        )


        st.write(
            "💰 Price: ₹",
            row["price"]
        )


        st.write(
            "⭐ Rating:",
            row["rating"]
        )


        st.write(
            "🧴 Skin Type:",
            row["skin_type"]
        )


    with col2:


        st.write(
            "🌿 Main Ingredients:"
        )


        st.write(
            row["ingredients"]
        )


        st.write(
            "✨ Product Use:"
        )


        st.write(
            row["product_claim"]
        )



    if row["official_link"]:


        st.markdown(
            f"🌐 [Official Website Open]({row['official_link']})"
        )
