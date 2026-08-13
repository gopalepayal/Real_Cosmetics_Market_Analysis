import streamlit as st
import pandas as pd
import sqlite3
import os
import plotly.express as px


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
        WHERE category = 'Face Pack'
        """,
        conn
    )

    conn.close()

    return df


# ================= PAGE =================

st.set_page_config(
    page_title="Face Pack Market Analysis",
    page_icon="🌿",
    layout="wide"
)


# ================= LOAD DATA =================

try:

    df = load_face_pack()

except Exception as e:

    st.error(e)
    st.stop()


df = df.fillna("Not Available")


# ================= NUMERIC COLUMNS =================

if "rating" in df.columns:

    df["rating"] = pd.to_numeric(
        df["rating"],
        errors="coerce"
    )


if "price" in df.columns:

    df["price"] = pd.to_numeric(
        df["price"],
        errors="coerce"
    )


if "reviews" in df.columns:

    df["reviews"] = pd.to_numeric(
        df["reviews"],
        errors="coerce"
    )


# ================= SIDEBAR =================

st.sidebar.title("🌿 Face Pack Filters")


# ================= SEARCH =================

search = st.sidebar.text_input(
    "🔎 Search Product"
)

if search:

    df = df[
        df["product_name"]
        .astype(str)
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]


# ================= SKIN TYPE =================

if "skin_type" in df.columns:

    skin_type_list = sorted(
        df["skin_type"]
        .astype(str)
        .unique()
        .tolist()
    )

    selected_skin_type = st.sidebar.selectbox(
        "Select Skin Type",
        ["All"] + skin_type_list
    )

    if selected_skin_type != "All":

        df = df[
            df["skin_type"]
            == selected_skin_type
        ]


# ================= SKIN TONE =================

SKIN_TONES = [
    "Very Fair",
    "Fair",
    "Wheatish",
    "Light Brown",
    "Medium Brown",
    "Deep Brown"
]


if "skin_tone" in df.columns:

    selected_skin_tone = st.sidebar.selectbox(
        "Select Skin Tone",
        ["All"] + SKIN_TONES
    )

    if selected_skin_tone != "All":

        df = df[
            df["skin_tone"]
            .astype(str)
            .str.contains(
                selected_skin_tone,
                case=False,
                na=False
            )
        ]


# ================= SKIN CONCERN =================

if "skin_concern" in df.columns:

    concern_values = []

    for value in df["skin_concern"]:

        if value != "Not Available":

            items = str(value).split(",")

            for item in items:

                item = item.strip()

                if item:
                    concern_values.append(item)


    concern_list = sorted(
        set(concern_values)
    )


    selected_concern = st.sidebar.selectbox(
        "Select Skin Concern",
        ["All"] + concern_list
    )


    if selected_concern != "All":

        df = df[
            df["skin_concern"]
            .astype(str)
            .str.contains(
                selected_concern,
                case=False,
                na=False
            )
        ]


# ================= TITLE =================

st.title(
    "🌿 Face Pack Market Intelligence Dashboard"
)


st.caption(
    "Indian Skincare Market Analysis"
)


# ================= KPI =================

c1, c2, c3, c4 = st.columns(4)


with c1:

    st.metric(
        "Total Products",
        len(df)
    )


with c2:

    avg_rating = df["rating"].mean()

    st.metric(
        "Average Rating",
        round(avg_rating, 2)
        if not pd.isna(avg_rating)
        else "NA"
    )


with c3:

    avg_price = df["price"].mean()

    st.metric(
        "Average Price",
        "₹" + str(round(avg_price))
        if not pd.isna(avg_price)
        else "NA"
    )


with c4:

    st.metric(
        "Brands",
        df["brand"].nunique()
    )


st.divider()


# ================= PRODUCT DETAILS =================

st.subheader(
    "🛍 Product Details"
)


if len(df) == 0:

    st.warning(
        "No products found for the selected filters."
    )

else:

    for _, row in df.iterrows():

        with st.expander(
            row["product_name"]
        ):

            col1, col2 = st.columns(2)


            # ================= LEFT =================

            with col1:

                st.write("### Brand")

                st.write(
                    row["brand"]
                )


                st.write("### Price")

                st.write(
                    "₹",
                    row["price"]
                )


                st.write("### Rating")

                st.write(
                    row["rating"]
                )


                st.write("### Reviews")

                st.write(
                    row["reviews"]
                )


                st.write("### Skin Type")

                st.write(
                    row["skin_type"]
                )


                st.write("### Skin Tone")

                st.write(
                    row["skin_tone"]
                )


            # ================= RIGHT =================

            with col2:

                st.write(
                    "### Hero Ingredients"
                )

                st.write(
                    row["ingredients"]
                )


                st.write(
                    "### Skin Concern"
                )

                st.write(
                    row["skin_concern"]
                )


                st.write(
                    "### Product Use"
                )

                st.write(
                    row["product_claim"]
                )


                # ================= WEBSITE =================

                if (
                    row["official_link"]
                    != "Not Available"
                ):

                    st.link_button(
                        "🌐 Official Website",
                        row["official_link"]
                    )


st.divider()


# ================= MARKET ANALYSIS =================

st.subheader(
    "📈 Market Analysis"
)


if len(df) > 0:


    # ================= BRAND COUNT =================

    brand_chart = (
        df
        .groupby("brand")
        .size()
        .reset_index(
            name="Products"
        )
    )


    fig1 = px.bar(
        brand_chart,
        x="brand",
        y="Products",
        title="Products By Brand"
    )


    st.plotly_chart(
        fig1,
        use_container_width=True
    )


    # ================= RATING =================

    rating_chart = (
        df
        .dropna(
            subset=["rating"]
        )
        .groupby("brand")["rating"]
        .mean()
        .reset_index()
    )


    fig2 = px.bar(
        rating_chart,
        x="brand",
        y="rating",
        title="Average Rating By Brand"
    )


    st.plotly_chart(
        fig2,
        use_container_width=True
    )


    # ================= PRICE =================

    fig3 = px.histogram(
        df,
        x="price",
        title="Price Distribution"
    )


    st.plotly_chart(
        fig3,
        use_container_width=True
    )


    # ================= INGREDIENTS =================

    if "ingredients" in df.columns:

        ingredient = (
            df["ingredients"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
            .value_counts()
            .reset_index()
        )


        ingredient.columns = [
            "Ingredient",
            "Count"
        ]


        fig4 = px.bar(
            ingredient.head(10),
            x="Ingredient",
            y="Count",
            title="Top Ingredients"
        )


        st.plotly_chart(
            fig4,
            use_container_width=True
        )


    # ================= SKIN TYPE ANALYSIS =================

    if "skin_type" in df.columns:

        skin_analysis = (
            df
            .groupby("skin_type")
            .size()
            .reset_index(
                name="Products"
            )
        )


        fig5 = px.pie(
            skin_analysis,
            names="skin_type",
            values="Products",
            title="Products By Skin Type"
        )


        st.plotly_chart(
            fig5,
            use_container_width=True
        )


    # ================= SKIN CONCERN ANALYSIS =================

    if "skin_concern" in df.columns:

        concern_data = []

        for value in df["skin_concern"]:

            if value != "Not Available":

                for item in str(value).split(","):

                    item = item.strip()

                    if item:

                        concern_data.append(
                            item
                        )


        if concern_data:

            concern_chart = (
                pd.Series(
                    concern_data
                )
                .value_counts()
                .reset_index()
            )


            concern_chart.columns = [
                "Concern",
                "Products"
            ]


            fig6 = px.bar(
                concern_chart.head(10),
                x="Concern",
                y="Products",
                title="Top Skin Concerns"
            )


            st.plotly_chart(
                fig6,
                use_container_width=True
            )


st.success(
    "Face Pack Dashboard Loaded Successfully ✅"
)