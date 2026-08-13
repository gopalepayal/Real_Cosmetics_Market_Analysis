import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

import streamlit as st
import pandas as pd

from database import create_connection

from charts_serum import (
    brand_chart,
    ingredient_chart,
    rating_chart
)



# -----------------------
# LOAD DATA
# -----------------------

def load_serum_data():

    conn = create_connection()

    query = """
    SELECT *
    FROM products
    WHERE category='Face Serum'
    """

    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()


    df = df.drop_duplicates(
        subset=[
            "product_name",
            "brand"
        ]
    )

    return df



# -----------------------
# PAGE DESIGN
# -----------------------

st.set_page_config(
    page_title="Indian Face Serum Intelligence",
    layout="wide"
)


st.title(
    "🧴 Indian Face Serum Market Intelligence"
)


st.write(
    "Category wise analysis of Indian Face Serum market"
)



df = load_serum_data()



# -----------------------
# SEARCH
# -----------------------

st.sidebar.header(
    "Search Serum"
)


search = st.sidebar.text_input(
    "Search Product / Brand"
)


if search:

    df = df[
        df["product_name"]
        .str.contains(
            search,
            case=False,
            na=False
        )
        |
        df["brand"]
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]



# -----------------------
# KPI CARDS
# -----------------------

col1,col2,col3,col4 = st.columns(4)


with col1:

    st.metric(
        "Total Products",
        len(df)
    )


with col2:

    st.metric(
        "Average Rating",
        round(
            df["rating"].mean(),
            2
        )
    )


with col3:

    st.metric(
        "Average Price",
        "₹"+str(
            round(
                df["price"].mean()
            )
        )
    )


with col4:

    st.metric(
        "Brands",
        df["brand"].nunique()
    )



# -----------------------
# CHARTS
# -----------------------

st.subheader(
    "Brand Performance"
)


st.plotly_chart(
    brand_chart(df),
    use_container_width=True
)



col1,col2 = st.columns(2)


with col1:

    st.subheader(
        "Popular Ingredients"
    )

    st.plotly_chart(
        ingredient_chart(df),
        use_container_width=True
    )


with col2:

    st.subheader(
        "Rating Distribution"
    )

    st.plotly_chart(
        rating_chart(df),
        use_container_width=True
    )



# -----------------------
# TOP PRODUCTS
# -----------------------

st.subheader(
    "Top Face Serum Products"
)


df["Score"] = (
    df["rating"] * 20
    +
    df["reviews"]/1000
)


top = (
    df[
        [
            "product_name",
            "brand",
            "rating",
            "reviews",
            "price",
            "website"
        ]
    ]
    .sort_values(
        "rating",
        ascending=False
    )
    .head(10)
)



st.dataframe(
    top,
    use_container_width=True
)



# -----------------------
# WEBSITE LINKS
# -----------------------

st.subheader(
    "Official Product Websites"
)


for index,row in top.iterrows():

    st.markdown(
        f"""
        **{row['product_name']}**
        
        Brand: {row['brand']}
        
        Website:
        {row['website']}
        """
    )