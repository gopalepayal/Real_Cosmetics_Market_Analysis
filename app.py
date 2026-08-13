import os
import re
import html
import sqlite3
import pandas as pd
import streamlit as st
import plotly.express as px


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="SkinCare Market Intelligence",
    page_icon="💄",
    layout="wide"
)


# =========================================================
# CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background:#f7f9fc;
    color:#17324d;
}

[data-testid="stSidebar"] {
    background:#ffffff;
    border-right:1px solid #d9e2ec;
}

[data-testid="stSidebar"] * {
    color:#17324d !important;
}

h1,h2,h3,h4 {
    color:#123b5d !important;
}

.hero-box,
.info-card,
.leader-card {
    background:#ffffff;
    border:1px solid #d9e2ec;
    border-radius:15px;
    padding:18px;
}

.hero-box {
    padding:25px;
    margin-bottom:20px;
}

.hero-title {
    color:#123b5d !important;
    font-size:32px;
    font-weight:800;
}

.hero-subtitle {
    color:#526b80 !important;
    font-size:17px;
    margin-top:5px;
}

.category-badge {
    display:inline-block;
    margin-top:15px;
    padding:8px 14px;
    border-radius:20px;
    background:#e8f2fb;
    color:#124b73 !important;
    font-weight:700;
}

.info-card,
.leader-card {
    min-height:125px;
}

.card-title,
.leader-title,
.product-label {
    color:#526b80 !important;
    font-size:13px;
    font-weight:800;
}

.card-value {
    color:#123b5d !important;
    font-size:28px;
    font-weight:800;
    margin-top:7px;
}

.card-small,
.leader-small {
    color:#65798a !important;
    font-size:13px;
    margin-top:5px;
}

.leader-value {
    color:#123b5d !important;
    font-size:19px;
    font-weight:800;
    margin-top:9px;
}

.section-title {
    color:#123b5d !important;
    font-size:23px;
    font-weight:800;
    margin:25px 0 12px;
}

.product-value {
    color:#17324d !important;
    font-size:15px;
    margin-bottom:10px;
}

[data-testid="stExpander"] {
    background:#ffffff;
    border:1px solid #d9e2ec;
    border-radius:12px;
}

[data-testid="stExpander"] summary * {
    color:#123b5d !important;
    font-weight:700 !important;
}

.stButton button,
.stDownloadButton button,
.stLinkButton a {
    background:#123b5d !important;
    color:#ffffff !important;
    border:none !important;
    font-weight:700 !important;
}

[data-baseweb="select"] * {
    color:#17324d !important;
}

.footer {
    text-align:center;
    margin-top:35px;
    padding:25px;
    color:#526b80 !important;
    font-size:14px;
}

.footer strong {
    color:#123b5d !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# DATABASE
# =========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_CANDIDATES = [
    os.path.join(BASE_DIR, "data", "india_market.db"),
    os.path.join(BASE_DIR, "data", "india.db"),
    os.path.join(BASE_DIR, "india_market.db"),
    os.path.join(BASE_DIR, "india.db"),
]


# =========================================================
# LOAD DATABASE
# =========================================================

def load_data():

    db = next(
        (p for p in DB_CANDIDATES if os.path.exists(p)),
        None
    )

    if not db:
        raise FileNotFoundError(
            "India database was not found."
        )

    conn = sqlite3.connect(db)

    try:

        tables = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table'",
            conn
        )["name"].tolist()

        table = (
            "products"
            if "products" in tables
            else next(
                (
                    x
                    for x in tables
                    if x != "sqlite_sequence"
                ),
                None
            )
        )

        if not table:
            raise Exception(
                "No product table found in the database."
            )

        return pd.read_sql_query(
            f'SELECT * FROM "{table}"',
            conn
        )

    finally:

        conn.close()


# =========================================================
# DATA LOAD
# =========================================================

try:

    df = load_data()

except Exception as e:

    st.error("Database Error")
    st.code(str(e))
    st.stop()


df = df.copy()

df.columns = [
    str(c).strip()
    for c in df.columns
]

df = df.fillna("")


# =========================================================
# NUMERIC COLUMNS
# =========================================================

for col in [
    "price",
    "rating",
    "reviews"
]:

    if col in df.columns:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )


# =========================================================
# HELPERS
# =========================================================

def safe_text(value):

    if pd.isna(value):
        return ""

    text = str(value).strip()

    if text.lower() in {
        "",
        "none",
        "nan",
        "null",
        "not available",
        "n/a",
        "na"
    }:
        return ""

    return text


def display_text(value):

    return safe_text(value) or "Not Available"


def clean_url(value):

    text = safe_text(value)

    match = re.search(
        r"https?://[^\s\]\)]+",
        text
    )

    return match.group(0) if match else ""


def split_values(value):

    text = safe_text(value)

    if not text:
        return []

    return [
        x.strip()
        for x in re.split(r",|;", text)
        if x.strip()
    ]


def contains_value(value, selected):

    values = [
        x.lower().strip()
        for x in split_values(value)
    ]

    return selected.lower().strip() in values


def real_value(value):

    return bool(safe_text(value))


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("💄 Market Filters")

st.sidebar.write(
    "Analyse the Indian cosmetics market."
)


# =========================================================
# CATEGORY
# =========================================================

category_order = [
    "Face Wash",
    "Face Serum",
    "Sunscreen",
    "Moisturizer",
    "Perfume",
    "Body Wash",
    "Hair Serum",
    "Shampoo",
    "Face Scrub",
    "Face Mask",
    "Hair Care Kit",
    "Face Pack",
    "Soap"
]


if "category" not in df.columns:

    st.error(
        "The database does not contain a category column."
    )

    st.stop()


existing = [
    safe_text(x)
    for x in df["category"].unique()
    if safe_text(x)
]


categories = []

for category in category_order:

    match = next(
        (
            x
            for x in existing
            if x.lower() == category.lower()
        ),
        None
    )

    if match:
        categories.append(match)


for category in existing:

    if category not in categories:
        categories.append(category)


if not categories:

    st.error("No categories found.")
    st.stop()


selected_category = st.sidebar.selectbox(
    "🛍 Select Category",
    categories
)


# =========================================================
# CATEGORY DATA
# =========================================================

data = df[
    df["category"]
    .astype(str)
    .str.strip()
    .str.lower()
    ==
    selected_category.lower()
].copy()


is_hair_category = selected_category.lower() in {
    "hair serum",
    "shampoo"
}


# =========================================================
# SEARCH
# =========================================================

search = st.sidebar.text_input(
    "🔎 Search Product"
)


if search.strip() and "product_name" in data.columns:

    data = data[
        data["product_name"]
        .astype(str)
        .str.contains(
            search.strip(),
            case=False,
            na=False,
            regex=False
        )
    ]


# =========================================================
# SOAP FILTER
# =========================================================

if (
    selected_category.lower() == "soap"
    and "soap_usage" in data.columns
):

    soap_usage = st.sidebar.selectbox(
        "🧼 Soap Usage",
        [
            "All",
            "Face Soap",
            "Body Soap",
            "Face & Body Soap",
            "Medical Soap"
        ]
    )

    if soap_usage != "All":

        data = data[
            data["soap_usage"]
            .astype(str)
            .str.strip()
            .str.lower()
            ==
            soap_usage.lower()
        ]


# =========================================================
# HAIR TYPE FILTER
# =========================================================

if is_hair_category and "hair_type" in data.columns:

    hair_types = sorted(
        {
            item
            for value in data["hair_type"]
            for item in split_values(value)
            if item
        }
    )

    if hair_types:

        selected_hair_type = st.sidebar.selectbox(
            "💇 Hair Type",
            ["All"] + hair_types
        )

        if selected_hair_type != "All":

            data = data[
                data["hair_type"].apply(
                    lambda value:
                    contains_value(
                        value,
                        selected_hair_type
                    )
                )
            ]


# =========================================================
# GENDER FILTER
# =========================================================

if is_hair_category and "gender" in data.columns:

    genders = ["Men", "Women", "Unisex"]

    selected_gender = st.sidebar.selectbox(
        "👤 Gender",
        ["All"] + genders
    )

    if selected_gender != "All":

        data = data[
            data["gender"]
            .astype(str)
            .str.strip()
            .str.lower()
            ==
            selected_gender.lower()
        ]


# =========================================================
# SKIN TYPE
# =========================================================

if (
    not is_hair_category
    and "skin_type" in data.columns
):

    skin_types = sorted(
        {
            item
            for value in data["skin_type"]
            for item in split_values(value)
            if item
        }
    )

    if skin_types:

        selected_skin_type = st.sidebar.selectbox(
            "🧴 Skin Type",
            ["All"] + skin_types
        )

        if selected_skin_type != "All":

            data = data[
                data["skin_type"].apply(
                    lambda value:
                    contains_value(
                        value,
                        selected_skin_type
                    )
                )
            ]


# =========================================================
# SKIN TONE
# =========================================================

if not is_hair_category:

    skin_tones = [
        "Very Fair",
        "Fair",
        "Wheatish",
        "Light Brown",
        "Medium Brown",
        "Deep Brown"
    ]

    selected_tone = st.sidebar.selectbox(
        "🎨 Skin Tone",
        ["All"] + skin_tones
    )

    if (
        selected_tone != "All"
        and "skin_tone" in data.columns
    ):

        data = data[
            data["skin_tone"].apply(
                lambda value:
                contains_value(
                    value,
                    selected_tone
                )
            )
        ]


# =========================================================
# CONCERN FILTER
# =========================================================

if is_hair_category:

    # -----------------------------------------
    # HAIR CONCERN
    # -----------------------------------------

    if "hair_concern" in data.columns:

        concerns = sorted(
            {
                concern.strip()
                for value in data["hair_concern"]
                for concern in split_values(value)
                if concern.strip()
            }
        )

        selected_concern = st.sidebar.selectbox(
            "🎯 Hair Concern",
            ["All"] + concerns
        )

        if selected_concern != "All":

            data = data[
                data["hair_concern"].apply(
                    lambda value:
                    contains_value(
                        value,
                        selected_concern
                    )
                )
            ]

else:

    # -----------------------------------------
    # SKIN CONCERN
    # -----------------------------------------

    if "skin_concern" in data.columns:

        concerns = sorted(
            {
                concern.strip()
                for value in df["skin_concern"]
                for concern in split_values(value)
                if concern.strip()
            }
        )

        selected_concern = st.sidebar.selectbox(
            "🎯 Skin Concern",
            ["All"] + concerns
        )

        if selected_concern != "All":

            data = data[
                data["skin_concern"].apply(
                    lambda value:
                    contains_value(
                        value,
                        selected_concern
                    )
                )
            ]


# =========================================================
# HERO
# =========================================================

st.markdown(
    f"""
<div class="hero-box">

<div class="hero-title">
💄 SkinCare Market Intelligence
</div>

<div class="hero-subtitle">
Indian Cosmetics Market Analysis
</div>

<div class="category-badge">
Currently analysing:
{html.escape(selected_category)}
</div>

</div>
""",
    unsafe_allow_html=True
)


# =========================================================
# KPI
# =========================================================

total = len(data)


avg_rating = (
    data["rating"].mean()
    if "rating" in data.columns and total
    else None
)


avg_price = (
    data["price"].mean()
    if "price" in data.columns and total
    else None
)


brands = (
    data["brand"].nunique()
    if "brand" in data.columns and total
    else 0
)


k1, k2, k3, k4 = st.columns(4)


cards = [

    (
        "TOTAL PRODUCTS",
        str(total),
        "Products matching filters"
    ),

    (
        "AVERAGE RATING",
        (
            f"⭐ {avg_rating:.2f}"
            if pd.notna(avg_rating)
            else "NA"
        ),
        "Customer rating"
    ),

    (
        "AVERAGE PRICE",
        (
            f"₹{avg_price:,.0f}"
            if pd.notna(avg_price)
            else "NA"
        ),
        "Average product price"
    ),

    (
        "BRANDS",
        str(brands),
        "Brands in selected market"
    )
]


for col, (title, value, small) in zip(
    [k1, k2, k3, k4],
    cards
):

    with col:

        st.markdown(
            f"""
<div class="info-card">

<div class="card-title">
{title}
</div>

<div class="card-value">
{value}
</div>

<div class="card-small">
{small}
</div>

</div>
""",
            unsafe_allow_html=True
        )


# =========================================================
# MARKET LEADERS
# =========================================================

st.markdown(
    '<div class="section-title">🏆 Market Leaders</div>',
    unsafe_allow_html=True
)


hp = "Not Available"
hpr = "NA"

hb = "Not Available"
hbr = "NA"

tb = "Not Available"
tbc = 0


if total:

    if (
        "product_name" in data.columns
        and "rating" in data.columns
    ):

        rating_data = data.dropna(
            subset=["rating"]
        )

        if len(rating_data):

            row = rating_data.loc[
                rating_data["rating"].idxmax()
            ]

            hp = display_text(
                row["product_name"]
            )

            hpr = f"{float(row['rating']):.2f}"


    if (
        "brand" in data.columns
        and "rating" in data.columns
    ):

        brand_rating = (
            data
            .dropna(subset=["rating"])
            .groupby("brand")["rating"]
            .mean()
            .sort_values(
                ascending=False
            )
        )

        if len(brand_rating):

            hb = display_text(
                brand_rating.index[0]
            )

            hbr = f"{float(brand_rating.iloc[0]):.2f}"


    if "brand" in data.columns:

        brand_count = (
            data["brand"]
            .astype(str)
            .value_counts()
        )

        if len(brand_count):

            tb = display_text(
                brand_count.index[0]
            )

            tbc = int(
                brand_count.iloc[0]
            )


leaders = [

    (
        "⭐ HIGHEST RATED PRODUCT",
        hp,
        f"Rating: {hpr}"
    ),

    (
        "🏅 HIGHEST RATED BRAND",
        hb,
        f"Average Rating: {hbr}"
    ),

    (
        "📦 TOP BRAND BY PRODUCTS",
        tb,
        f"Product Count: {tbc}"
    )
]


l1, l2, l3 = st.columns(3)


for col, (title, value, small) in zip(
    [l1, l2, l3],
    leaders
):

    with col:

        st.markdown(
            f"""
<div class="leader-card">

<div class="leader-title">
{title}
</div>

<div class="leader-value">
{html.escape(str(value))}
</div>

<div class="leader-small">
{small}
</div>

</div>
""",
            unsafe_allow_html=True
        )


# =========================================================
# PRODUCT DETAILS
# =========================================================

st.markdown(
    '<div class="section-title">🛍 Product Details</div>',
    unsafe_allow_html=True
)


if not total:

    st.warning(
        "No products found for the selected filters."
    )

else:

    for _, row in data.iterrows():

        name = display_text(
            row.get(
                "product_name",
                "Product"
            )
        )

        with st.expander(
            "🧴 " + name
        ):

            a, b = st.columns(2)

            # =============================================
            # LEFT
            # =============================================

            with a:

                fields = [
                    ("Brand", "brand"),
                    ("Price", "price"),
                    ("Rating", "rating"),
                    ("Reviews", "reviews"),
                ]

                if is_hair_category:

                    fields.extend([
                        ("Hair Type", "hair_type"),
                        ("Gender", "gender"),
                        ("Hair Concern", "hair_concern"),
                    ])

                else:

                    fields.extend([
                        ("Skin Type", "skin_type"),
                        ("Skin Tone", "skin_tone"),
                        ("Skin Concern", "skin_concern"),
                    ])


                for label, key in fields:

                    if key not in row.index:
                        continue

                    value = safe_text(
                        row[key]
                    )

                    if not value:
                        continue


                    # =================================
                    # PRICE
                    # =================================

                    if key == "price":

                        try:

                            value = (
                                f"₹{float(row[key]):,.0f}"
                            )

                        except Exception:
                            pass


                    # =================================
                    # RATING
                    # =================================

                    elif key == "rating":

                        try:

                            value = (
                                f"⭐ {float(row[key]):.2f}"
                            )

                        except Exception:
                            pass


                    # =================================
                    # REVIEWS
                    # =================================

                    elif key == "reviews":

                        try:

                            value = (
                                f"{int(float(row[key])):,}"
                            )

                        except Exception:
                            pass


                    st.markdown(
                        f"""
<div class="product-label">
{label}
</div>
""",
                        unsafe_allow_html=True
                    )


                    if key in {
                        "skin_tone",
                        "skin_type",
                        "skin_concern",
                        "hair_type",
                        "hair_concern"
                    }:

                        values = split_values(
                            row[key]
                        )

                        value_html = "<br>".join(
                            html.escape(x)
                            for x in values
                        )

                        st.markdown(
                            f"""
<div class="product-value">
{value_html}
</div>
""",
                            unsafe_allow_html=True
                        )

                    else:

                        st.markdown(
                            f"""
<div class="product-value">
{html.escape(str(value))}
</div>
""",
                            unsafe_allow_html=True
                        )


            # =============================================
            # RIGHT
            # =============================================

            with b:

                for label, key in [
                    (
                        "Main Ingredients",
                        "ingredients"
                    ),
                    (
                        "Product Use",
                        "product_claim"
                    )
                ]:

                    if (
                        key in row.index
                        and real_value(row[key])
                    ):

                        st.markdown(
                            f"""
<div class="product-label">
{label}
</div>
""",
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            f"""
<div class="product-value">
{html.escape(safe_text(row[key]))}
</div>
""",
                            unsafe_allow_html=True
                        )


                if (
                    selected_category.lower() == "soap"
                    and "soap_usage" in row.index
                    and real_value(row["soap_usage"])
                ):

                    st.markdown(
                        '<div class="product-label">Soap Usage</div>',
                        unsafe_allow_html=True
                    )

                    st.markdown(
                        f"""
<div class="product-value">
{html.escape(
    safe_text(row["soap_usage"])
)}
</div>
""",
                        unsafe_allow_html=True
                    )


                if "official_link" in row.index:

                    url = clean_url(
                        row["official_link"]
                    )

                    if url:

                        st.markdown(
                            '<div class="product-label">Official Website</div>',
                            unsafe_allow_html=True
                        )

                        st.link_button(
                            "🌐 Visit Official Website",
                            url
                        )


# =========================================================
# EXPORT
# =========================================================

st.markdown(
    '<div class="section-title">📥 Export Market Data</div>',
    unsafe_allow_html=True
)


if total:

    csv = data.to_csv(
        index=False
    ).encode("utf-8")

    fname = (
        selected_category
        .lower()
        .replace(" ", "_")
        + "_market_analysis.csv"
    )

    st.download_button(
        "📥 Download Complete CSV",
        csv,
        fname,
        "text/csv"
    )

    st.caption(
        "CSV contains the filtered product-level market data."
    )


# =========================================================
# CHARTS
# =========================================================

st.markdown(
    '<div class="section-title">📈 Market Analysis</div>',
    unsafe_allow_html=True
)


def style_chart(fig):

    fig.update_layout(

        paper_bgcolor="#ffffff",

        plot_bgcolor="#ffffff",

        font=dict(
            color="#17324d"
        ),

        title_font=dict(
            color="#123b5d",
            size=20
        ),

        xaxis=dict(
            tickfont=dict(
                color="#17324d"
            ),
            title_font=dict(
                color="#17324d"
            )
        ),

        yaxis=dict(
            tickfont=dict(
                color="#17324d"
            ),
            title_font=dict(
                color="#17324d"
            )
        ),

        margin=dict(
            l=55,
            r=25,
            t=70,
            b=70
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#d9e2ec"
    )

    fig.update_yaxes(
        gridcolor="#e6edf3",
        linecolor="#d9e2ec"
    )

    return fig


if total:

    # =====================================================
    # BRAND PRODUCTS
    # =====================================================

    if "brand" in data.columns:

        x = (
            data
            .groupby("brand")
            .size()
            .reset_index(
                name="Products"
            )
            .sort_values(
                "Products",
                ascending=False
            )
        )

        if len(x):

            fig = px.bar(
                x,
                x="brand",
                y="Products",
                text="Products",
                title="Products By Brand"
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(
                    color="#17324d",
                    size=13
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # BRAND RATING
    # =====================================================

    if (
        "brand" in data.columns
        and "rating" in data.columns
    ):

        x = (
            data
            .dropna(subset=["rating"])
            .groupby("brand")["rating"]
            .mean()
            .reset_index()
            .sort_values(
                "rating",
                ascending=False
            )
        )

        if len(x):

            fig = px.bar(
                x,
                x="brand",
                y="rating",
                text="rating",
                title="Average Rating By Brand"
            )

            fig.update_traces(
                texttemplate="%{text:.2f}",
                textposition="outside",
                textfont=dict(
                    color="#17324d"
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # PRICE
    # =====================================================

    if "price" in data.columns:

        x = data.dropna(
            subset=["price"]
        )

        if len(x):

            fig = px.histogram(
                x,
                x="price",
                nbins=15,
                title="Price Distribution"
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # INGREDIENTS
    # =====================================================

    if "ingredients" in data.columns:

        x = (
            data["ingredients"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        x = x[
            ~x.str.lower().isin(
                [
                    "",
                    "none",
                    "nan",
                    "not available"
                ]
            )
        ]

        x = (
            x.value_counts()
            .head(10)
            .reset_index()
        )

        x.columns = [
            "Ingredient",
            "Products"
        ]

        if len(x):

            fig = px.bar(
                x,
                x="Ingredient",
                y="Products",
                text="Products",
                title="Top 10 Ingredients"
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(
                    color="#17324d"
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # HAIR CONCERN
    # =====================================================

    if (
        is_hair_category
        and "hair_concern" in data.columns
    ):

        x = (
            data["hair_concern"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        x = x[
            ~x.str.lower().isin(
                [
                    "",
                    "none",
                    "nan",
                    "not available"
                ]
            )
        ]

        x = (
            x.value_counts()
            .reset_index()
        )

        x.columns = [
            "Hair Concern",
            "Products"
        ]

        if len(x):

            fig = px.bar(
                x,
                x="Hair Concern",
                y="Products",
                text="Products",
                title="Products By Hair Concern"
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(
                    color="#17324d"
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # HAIR TYPE
    # =====================================================

    if (
        is_hair_category
        and "hair_type" in data.columns
    ):

        x = (
            data["hair_type"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        x = x[
            ~x.str.lower().isin(
                [
                    "",
                    "none",
                    "nan",
                    "not available"
                ]
            )
        ]

        x = (
            x.value_counts()
            .reset_index()
        )

        x.columns = [
            "Hair Type",
            "Products"
        ]

        if len(x):

            fig = px.bar(
                x,
                x="Hair Type",
                y="Products",
                text="Products",
                title="Products By Hair Type"
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(
                    color="#17324d"
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # GENDER
    # =====================================================

    if (
        is_hair_category
        and "gender" in data.columns
    ):

        x = (
            data["gender"]
            .astype(str)
            .str.strip()
        )

        x = x[
            ~x.str.lower().isin(
                [
                    "",
                    "none",
                    "nan",
                    "not available"
                ]
            )
        ]

        x = (
            x.value_counts()
            .reset_index()
        )

        x.columns = [
            "Gender",
            "Products"
        ]

        if len(x):

            fig = px.bar(
                x,
                x="Gender",
                y="Products",
                text="Products",
                title="Products By Gender"
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(
                    color="#17324d"
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # SKIN TONE
    # =====================================================

    if (
        not is_hair_category
        and "skin_tone" in data.columns
    ):

        x = (
            data["skin_tone"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        x = x[
            ~x.str.lower().isin(
                [
                    "",
                    "none",
                    "nan",
                    "not available"
                ]
            )
        ]

        x = (
            x.value_counts()
            .reset_index()
        )

        x.columns = [
            "Skin Tone",
            "Products"
        ]

        if len(x):

            fig = px.bar(
                x,
                x="Skin Tone",
                y="Products",
                text="Products",
                title="Products By Skin Tone"
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(
                    color="#17324d"
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # SKIN CONCERN
    # =====================================================

    if (
        not is_hair_category
        and "skin_concern" in data.columns
    ):

        x = (
            data["skin_concern"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        x = x[
            ~x.str.lower().isin(
                [
                    "",
                    "none",
                    "nan",
                    "not available"
                ]
            )
        ]

        x = (
            x.value_counts()
            .reset_index()
        )

        x.columns = [
            "Skin Concern",
            "Products"
        ]

        if len(x):

            fig = px.bar(
                x,
                x="Skin Concern",
                y="Products",
                text="Products",
                title="Products By Skin Concern"
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(
                    color="#17324d"
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


    # =====================================================
    # SOAP
    # =====================================================

    if (
        selected_category.lower() == "soap"
        and "soap_usage" in data.columns
    ):

        x = (
            data["soap_usage"]
            .astype(str)
            .str.strip()
        )

        x = x[
            ~x.str.lower().isin(
                [
                    "",
                    "none",
                    "nan",
                    "not available"
                ]
            )
        ]

        x = (
            x.value_counts()
            .reset_index()
        )

        x.columns = [
            "Soap Usage",
            "Products"
        ]

        if len(x):

            fig = px.bar(
                x,
                x="Soap Usage",
                y="Products",
                text="Products",
                title="Soap Usage Analysis"
            )

            fig.update_traces(
                textposition="outside",
                textfont=dict(
                    color="#17324d"
                )
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )


else:

    st.info(
        "Charts will appear when products match the selected filters."
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
<div class="footer">

💄 <strong>SkinCare Market Intelligence</strong><br>

Indian Cosmetics Market Analysis

<br><br>

© 2026 Payal

</div>
""",
    unsafe_allow_html=True
)