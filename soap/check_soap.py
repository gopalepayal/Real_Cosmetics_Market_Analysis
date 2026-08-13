import streamlit as st
import pandas as pd
import sqlite3
import os
import re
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
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: "Segoe UI", Arial, sans-serif;
}

.stApp {
    background: #f8f7fb;
}

/* ---------------- SIDEBAR ---------------- */

section[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e7e3ed;
}

section[data-testid="stSidebar"] h3 {
    color: #29253d !important;
    font-weight: 800;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label {
    color: #514c63 !important;
    font-weight: 600;
}

/* ---------------- SELECTBOX ---------------- */

div[data-baseweb="select"] > div {
    background-color: #11131a !important;
    border-radius: 12px !important;
    border: 1px solid #11131a !important;
}

div[data-baseweb="select"] * {
    color: #ffffff !important;
}

div[data-baseweb="select"] svg {
    fill: #ffffff !important;
}

/* ---------------- TEXT INPUT ---------------- */

div[data-testid="stTextInput"] input {
    background: #ffffff !important;
    color: #22202d !important;
    border: 2px solid #29253d !important;
    border-radius: 12px !important;
}

/* ---------------- HERO ---------------- */

.hero-card {
    background: linear-gradient(
        135deg,
        #ffffff 0%,
        #fff8fb 100%
    );
    padding: 28px 32px;
    border-radius: 22px;
    border: 1px solid #ebe5ee;
    box-shadow: 0 8px 25px rgba(48, 39, 70, 0.06);
    margin-bottom: 22px;
}

.hero-title {
    font-size: 32px;
    font-weight: 800;
    color: #29253d;
    margin-bottom: 8px;
}

.hero-subtitle {
    font-size: 16px;
    color: #625d70;
    line-height: 1.6;
    margin-bottom: 15px;
}

.category-badge {
    display: inline-block;
    background: #f3e8f0;
    color: #6f3659;
    padding: 8px 15px;
    border-radius: 20px;
    font-size: 14px;
    font-weight: 700;
}

/* ---------------- KPI ---------------- */

.kpi-card {
    background: #ffffff;
    border: 1px solid #ebe6ef;
    border-radius: 18px;
    padding: 22px;
    min-height: 145px;
    box-shadow: 0 6px 20px rgba(50, 40, 70, 0.05);
}

.kpi-title {
    font-size: 13px;
    font-weight: 800;
    color: #716b7c;
    letter-spacing: 1px;
}

.kpi-value {
    font-size: 30px;
    font-weight: 800;
    color: #29253d;
    margin-top: 8px;
}

.kpi-small {
    font-size: 13px;
    color: #777184;
    margin-top: 7px;
}

/* ---------------- SECTION TITLES ---------------- */

.section-title {
    font-size: 23px;
    font-weight: 800;
    color: #29253d;
    margin-top: 15px;
    margin-bottom: 15px;
}

/* ---------------- LEADERS ---------------- */

.leader-card {
    background: #ffffff;
    border: 1px solid #ebe6ef;
    border-radius: 18px;
    padding: 20px;
    min-height: 140px;
    box-shadow: 0 6px 20px rgba(50, 40, 70, 0.05);
}

.leader-title {
    font-size: 13px;
    font-weight: 800;
    color: #756d7d;
    letter-spacing: 0.7px;
}

.leader-value {
    font-size: 20px;
    font-weight: 800;
    color: #29253d;
    margin-top: 12px;
}

.leader-small {
    font-size: 13px;
    color: #716a78;
    margin-top: 8px;
}

/* ---------------- PRODUCT EXPANDER ---------------- */

div[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid #ebe6ef;
    border-radius: 15px;
    margin-bottom: 8px;
}

div[data-testid="stExpander"] summary {
    color: #29253d !important;
    font-weight: 700 !important;
}

/* ---------------- GENERAL TEXT ---------------- */

.stMarkdown,
.stMarkdown p,
.stMarkdown li {
    color: #29253d;
}

/* ---------------- BUTTON ---------------- */

.stDownloadButton button {
    background: #29253d !important;
    color: #ffffff !important;
    border-radius: 10px !important;
    border: none !important;
    font-weight: 700 !important;
}

/* ---------------- FOOTER ---------------- */

.footer {
    text-align: center;
    padding: 25px;
    color: #625d70;
    font-size: 14px;
}

.footer strong {
    color: #29253d;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# DATABASE
# =========================================================

DB_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "data",
    "india_market.db"
)


def load_data():
    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql_query(
        "SELECT * FROM products",
        conn
    )

    conn.close()

    return df


# =========================================================
# CLEAN URL
# =========================================================

def clean_url(value):

    if pd.isna(value):
        return ""

    value = str(value).strip()

    match = re.search(
        r"https?://[^\s\]\)]+",
        value
    )

    if match:
        return match.group(0)

    return ""


# =========================================================
# SKIN DATA
# =========================================================

SKIN_TONES = [
    "Very Fair",
    "Fair",
    "Wheatish",
    "Light Brown",
    "Medium Brown",
    "Deep Brown"
]

SKIN_CONCERNS = [
    "Acne",
    "Blackheads",
    "Whiteheads",
    "Open Pores",
    "Dryness",
    "Oiliness",
    "Dullness",
    "Sensitivity",
    "Pigmentation",
    "Melasma",
    "Tan",
    "Wrinkles",
    "Fine Lines",
    "Sagging",
    "Puffy Eyes",
    "Dark Circles",
    "Uneven Texture",
    "Uneven Skin Tone",
    "Redness",
    "Itching",
    "Dehydration",
    "Roughness",
    "Dark Spots",
    "Rough/Bumpy Skin",
    "Body Acne",
    "Body Odour"
]

# =========================================================
# LOAD DATABASE
# =========================================================

try:

    df = load_data()

except Exception as e:

    st.error("Database Error: " + str(e))
    st.stop()

# =========================================================
# BASIC CLEANING
# =========================================================

df = df.fillna("Not Available")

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

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    """
    <h2 style="
        color:#29253d;
        font-size:27px;
        font-weight:800;
        margin-bottom:2px;
    ">
        💄 SkinCare Filters
    </h2>

    <p style="
        color:#817b8d;
        font-size:14px;
        margin-top:0;
        margin-bottom:25px;
    ">
        Indian Cosmetics Market
    </p>
    """,
    unsafe_allow_html=True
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
    "Face Scrub",
    "Face Mask",
    "Hair Care Kit",
    "Face Pack",
    "Soap"
]

category_list = []

if "category" in df.columns:

    existing_categories = (
        df["category"]
        .astype(str)
        .str.strip()
        .unique()
        .tolist()
    )

    for category in category_order:

        if category in existing_categories:
            category_list.append(category)

    for category in existing_categories:

        if category not in category_list:
            category_list.append(category)

if len(category_list) == 0:

    st.error("No category found in database.")
    st.stop()

selected_category = st.sidebar.selectbox(
    "🛍 Select Category",
    category_list
)

# =========================================================
# CATEGORY DATA
# =========================================================

data = df[
    df["category"].astype(str).str.strip()
    == selected_category
].copy()

# =========================================================
# SEARCH
# =========================================================

search = st.sidebar.text_input(
    "🔎 Search Product"
)

if search:

    if "product_name" in data.columns:

        data = data[
            data["product_name"]
            .astype(str)
            .str.contains(
                search,
                case=False,
                na=False
            )
        ]

# =========================================================
# SOAP FILTER
# =========================================================

if selected_category == "Soap":

    soap_options = [
        "All",
        "Face Soap",
        "Body Soap",
        "Face & Body Soap",
        "Medical Soap"
    ]

    selected_soap_usage = st.sidebar.selectbox(
        "🧼 Soap Usage",
        soap_options
    )

    if selected_soap_usage != "All":

        if "soap_usage" in data.columns:

            data = data[
                data["soap_usage"]
                .astype(str)
                .str.strip()
                .str.lower()
                == selected_soap_usage.lower()
            ]

# =========================================================
# SKIN TYPE
# =========================================================

selected_skin_type = "All"

if "skin_type" in data.columns:

    skin_type_values = []

    for value in data["skin_type"].unique():

        value = str(value).strip()

        if value not in [
            "",
            "None",
            "Not Available",
            "nan"
        ]:

            skin_type_values.append(value)

    skin_type_values = sorted(
        set(skin_type_values)
    )

    selected_skin_type = st.sidebar.selectbox(
        "🧴 Skin Type",
        ["All"] + skin_type_values
    )

    if selected_skin_type != "All":

        data = data[
            data["skin_type"]
            .astype(str)
            .str.contains(
                selected_skin_type,
                case=False,
                na=False
            )
        ]

# =========================================================
# SKIN TONE
# =========================================================

selected_skin_tone = st.sidebar.selectbox(
    "🎨 Skin Tone",
    ["All"] + SKIN_TONES
)

if selected_skin_tone != "All":

    if "skin_tone" in data.columns:

        def tone_match(value):

            values = [
                x.strip().lower()
                for x in str(value).split(",")
            ]

            selected = selected_skin_tone.lower()

            return (
                selected in values
                or "all skin tones" in values
            )

        data = data[
            data["skin_tone"].apply(
                tone_match
            )
        ]

# =========================================================
# SKIN CONCERN
# =========================================================

available_concerns = set(
    SKIN_CONCERNS
)

if "skin_concern" in df.columns:

    for value in df["skin_concern"].astype(str):

        for concern in value.split(","):

            concern = concern.strip()

            if concern not in [
                "",
                "None",
                "Not Available",
                "nan"
            ]:

                available_concerns.add(
                    concern
                )

available_concerns = sorted(
    available_concerns
)

selected_skin_concern = st.sidebar.selectbox(
    "🎯 Skin Concern",
    ["All"] + available_concerns
)

if selected_skin_concern != "All":

    if "skin_concern" in data.columns:

        def concern_match(value):

            values = [
                x.strip().lower()
                for x in str(value).split(",")
            ]

            return (
                selected_skin_concern.lower()
                in values
            )

        data = data[
            data["skin_concern"].apply(
                concern_match
            )
        ]

# =========================================================
# HERO SECTION
# =========================================================

st.markdown(
    f"""
    <div class="hero-card">

        <div class="hero-title">
            ✨ SkinCare Market Intelligence
        </div>

        <div class="hero-subtitle">
            Data-driven analysis of Indian cosmetics products,
            brands, ratings, prices, ingredients and consumer
            skin needs.
        </div>

        <span class="category-badge">
            Currently analysing: {selected_category}
        </span>

    </div>
    """,
    unsafe_allow_html=True
)

# =========================================================
# KPI CALCULATIONS
# =========================================================

total_products = len(data)

if len(data) > 0 and "rating" in data.columns:

    avg_rating = data["rating"].mean()

else:

    avg_rating = None

if len(data) > 0 and "price" in data.columns:

    avg_price = data["price"].mean()

else:

    avg_price = None

if len(data) > 0 and "brand" in data.columns:

    total_brands = data["brand"].nunique()

else:

    total_brands = 0

# =========================================================
# KPI CARDS
# =========================================================

c1, c2, c3, c4 = st.columns(4)

with c1:

    st.markdown(
        f"""
        <div class="kpi-card">

            <div class="kpi-title">
                TOTAL PRODUCTS
            </div>

            <div class="kpi-value">
                {total_products}
            </div>

            <div class="kpi-small">
                Products matching filters
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

with c2:

    if pd.notna(avg_rating):
        rating_text = f"⭐ {avg_rating:.2f}"
    else:
        rating_text = "NA"

    st.markdown(
        f"""
        <div class="kpi-card">

            <div class="kpi-title">
                AVERAGE RATING
            </div>

            <div class="kpi-value">
                {rating_text}
            </div>

            <div class="kpi-small">
                Customer rating
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

with c3:

    if pd.notna(avg_price):
        price_text = f"₹{avg_price:,.0f}"
    else:
        price_text = "NA"

    st.markdown(
        f"""
        <div class="kpi-card">

            <div class="kpi-title">
                AVERAGE PRICE
            </div>

            <div class="kpi-value">
                {price_text}
            </div>

            <div class="kpi-small">
                Average product price
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

with c4:

    st.markdown(
        f"""
        <div class="kpi-card">

            <div class="kpi-title">
                BRANDS
            </div>

            <div class="kpi-value">
                {total_brands}
            </div>

            <div class="kpi-small">
                Brands in selected market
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

highest_product = "Not Available"
highest_product_rating = "NA"

highest_brand = "Not Available"
highest_brand_rating = "NA"

top_brand = "Not Available"
top_brand_count = 0

if len(data) > 0:

    # Highest rated product

    if (
        "product_name" in data.columns
        and "rating" in data.columns
    ):

        rated_products = data.dropna(
            subset=["rating"]
        )

        if len(rated_products) > 0:

            top_product_row = rated_products.loc[
                rated_products["rating"].idxmax()
            ]

            highest_product = str(
                top_product_row["product_name"]
            )

            highest_product_rating = (
                f"{top_product_row['rating']:.2f}"
            )

    # Highest rated brand

    if (
        "brand" in data.columns
        and "rating" in data.columns
    ):

        brand_rating = (
            data.dropna(
                subset=["rating"]
            )
            .groupby("brand")["rating"]
            .mean()
            .sort_values(
                ascending=False
            )
        )

        if len(brand_rating) > 0:

            highest_brand = str(
                brand_rating.index[0]
            )

            highest_brand_rating = (
                f"{brand_rating.iloc[0]:.2f}"
            )

    # Top brand

    if "brand" in data.columns:

        brand_count = (
            data["brand"]
            .value_counts()
        )

        if len(brand_count) > 0:

            top_brand = str(
                brand_count.index[0]
            )

            top_brand_count = int(
                brand_count.iloc[0]
            )

l1, l2, l3 = st.columns(3)

with l1:

    st.markdown(
        f"""
        <div class="leader-card">

            <div class="leader-title">
                ⭐ HIGHEST RATED PRODUCT
            </div>

            <div class="leader-value">
                {highest_product}
            </div>

            <div class="leader-small">
                Rating: {highest_product_rating}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

with l2:

    st.markdown(
        f"""
        <div class="leader-card">

            <div class="leader-title">
                🏅 HIGHEST RATED BRAND
            </div>

            <div class="leader-value">
                {highest_brand}
            </div>

            <div class="leader-small">
                Average Rating: {highest_brand_rating}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

with l3:

    st.markdown(
        f"""
        <div class="leader-card">

            <div class="leader-title">
                📦 TOP BRAND BY PRODUCTS
            </div>

            <div class="leader-value">
                {top_brand}
            </div>

            <div class="leader-small">
                Product Count: {top_brand_count}
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

st.divider()

# =========================================================
# PRODUCT DETAILS
# =========================================================

st.markdown(
    '<div class="section-title">🛍 Product Details</div>',
    unsafe_allow_html=True
)

if len(data) == 0:

    st.warning(
        "No products found for the selected filters."
    )

else:

    for _, row in data.iterrows():

        product_name = str(
            row.get(
                "product_name",
                "Product"
            )
        )

        with st.expander(
            f"🧴 {product_name}"
        ):

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("### Brand")

                st.write(
                    row.get(
                        "brand",
                        "Not Available"
                    )
                )

                st.markdown("### Price")

                price = row.get(
                    "price",
                    None
                )

                if pd.isna(price):

                    st.write(
                        "Not Available"
                    )

                else:

                    st.write(
                        f"₹{price:,.0f}"
                    )

                st.markdown("### Rating")

                rating = row.get(
                    "rating",
                    None
                )

                if pd.isna(rating):

                    st.write(
                        "Not Available"
                    )

                else:

                    st.write(
                        f"⭐ {rating:.2f}"
                    )

                if "reviews" in row.index:

                    st.markdown("### Reviews")

                    reviews = row["reviews"]

                    if pd.isna(reviews):

                        st.write(
                            "Not Available"
                        )

                    else:

                        st.write(
                            f"{int(reviews):,}"
                        )

                st.markdown("### Skin Type")

                st.write(
                    row.get(
                        "skin_type",
                        "Not Available"
                    )
                )

                if "skin_tone" in row.index:

                    st.markdown("### Skin Tone")

                    st.write(
                        row["skin_tone"]
                    )

                if "skin_concern" in row.index:

                    st.markdown("### Skin Concern")

                    st.write(
                        row["skin_concern"]
                    )

            with col2:

                st.markdown(
                    "### Main Ingredients"
                )

                st.write(
                    row.get(
                        "ingredients",
                        "Not Available"
                    )
                )

                st.markdown(
                    "### Product Use"
                )

                product_use = row.get(
                    "product_claim",
                    ""
                )

                if (
                    pd.isna(product_use)
                    or str(product_use).strip()
                    in [
                        "",
                        "None",
                        "Not Available"
                    ]
                ):

                    st.write(
                        "Product use information not available"
                    )

                else:

                    st.write(
                        product_use
                    )

                if selected_category == "Soap":

                    if "soap_usage" in row.index:

                        st.markdown(
                            "### Soap Usage"
                        )

                        st.write(
                            row["soap_usage"]
                        )

                if "official_link" in row.index:

                    url = clean_url(
                        row["official_link"]
                    )

                    if url:

                        st.link_button(
                            "🌐 Official Website",
                            url
                        )

# =========================================================
# EXPORT
# =========================================================

st.divider()

st.markdown(
    '<div class="section-title">📥 Export Market Data</div>',
    unsafe_allow_html=True
)

if len(data) > 0:

    download_data = data.copy()

    csv_data = download_data.to_csv(
        index=False
    ).encode("utf-8")

    file_name = (
        selected_category
        .lower()
        .replace(" ", "_")
        + "_market_analysis.csv"
    )

    st.download_button(
        label="📥 Download Complete CSV",
        data=csv_data,
        file_name=file_name,
        mime="text/csv"
    )

    st.caption(
        "CSV contains the filtered product-level market data."
    )

# =========================================================
# MARKET ANALYSIS
# =========================================================

st.markdown(
    '<div class="section-title">📈 Market Analysis</div>',
    unsafe_allow_html=True
)

if len(data) == 0:

    st.info(
        "Charts will appear when products match the selected filters."
    )

else:

    # =====================================================
    # COMMON PLOTLY FONT SETTINGS
    # =====================================================

    dark_font = "#29253d"
    grid_color = "#e7e2ec"
    bar_color = "#d5a46a"

    # =====================================================
    # PRODUCTS BY BRAND
    # =====================================================

    if "brand" in data.columns:

        brand_chart = (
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

        fig1 = px.bar(
            brand_chart,
            x="brand",
            y="Products",
            text="Products",
            title="Products By Brand"
        )

        fig1.update_traces(
            marker_color=bar_color,
            textfont_color=dark_font
        )

        fig1.update_layout(
            paper_bgcolor="#ffffff",
            plot_bgcolor="#ffffff",
            font=dict(
                color=dark_font,
                family="Segoe UI"
            ),
            title=dict(
                font=dict(
                    color=dark_font,
                    size=20
                )
            ),
            xaxis=dict(
                title=dict(
                    text="Brand",
                    font=dict(
                        color=dark_font,
                        size=15
                    )
                ),
                tickfont=dict(
                    color=dark_font,
                    size=12
                ),
                gridcolor=grid_color,
                tickangle=-35
            ),
            yaxis=dict(
                title=dict(
                    text="Products",
                    font=dict(
                        color=dark_font,
                        size=15
                    )
                ),
                tickfont=dict(
                    color=dark_font,
                    size=12
                ),
                gridcolor=grid_color
            )
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    # =====================================================
    # AVERAGE RATING BY BRAND
    # =====================================================

    if (
        "brand" in data.columns
        and "rating" in data.columns
    ):

        rating_chart = (
            data
            .dropna(
                subset=["rating"]
            )
            .groupby("brand")["rating"]
            .mean()
            .reset_index()
            .sort_values(
                "rating",
                ascending=False
            )
        )

        if len(rating_chart) > 0:

            fig2 = px.bar(
                rating_chart,
                x="brand",
                y="rating",
                text="rating",
                title="Average Rating By Brand"
            )

            fig2.update_traces(
                marker_color=bar_color,
                texttemplate="%{text:.2f}",
                textposition="outside",
                textfont_color=dark_font
            )

            fig2.update_layout(
                paper_bgcolor="#ffffff",
                plot_bgcolor="#ffffff",
                font=dict(
                    color=dark_font,
                    family="Segoe UI"
                ),
                title=dict(
                    font=dict(
                        color=dark_font,
                        size=20
                    )
                ),
                xaxis=dict(
                    title=dict(
                        text="Brand",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    tickangle=-35,
                    gridcolor=grid_color
                ),
                yaxis=dict(
                    title=dict(
                        text="Average Rating",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    gridcolor=grid_color
                )
            )

            st.plotly_chart(
                fig2,
                use_container_width=True
            )

    # =====================================================
    # PRICE DISTRIBUTION
    # =====================================================

    if "price" in data.columns:

        price_data = data.dropna(
            subset=["price"]
        )

        if len(price_data) > 0:

            fig3 = px.histogram(
                price_data,
                x="price",
                nbins=12,
                title="Price Distribution"
            )

            fig3.update_traces(
                marker_color=bar_color
            )

            fig3.update_layout(
                paper_bgcolor="#ffffff",
                plot_bgcolor="#ffffff",
                font=dict(
                    color=dark_font,
                    family="Segoe UI"
                ),
                title=dict(
                    font=dict(
                        color=dark_font,
                        size=20
                    )
                ),
                xaxis=dict(
                    title=dict(
                        text="Price (₹)",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    gridcolor=grid_color
                ),
                yaxis=dict(
                    title=dict(
                        text="Number of Products",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    gridcolor=grid_color
                )
            )

            st.plotly_chart(
                fig3,
                use_container_width=True
            )

    # =====================================================
    # TOP INGREDIENTS
    # =====================================================

    if "ingredients" in data.columns:

        ingredient = (
            data["ingredients"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        ingredient = ingredient[
            ~ingredient.str.lower().isin(
                [
                    "",
                    "none",
                    "not available",
                    "nan"
                ]
            )
        ]

        ingredient = (
            ingredient
            .value_counts()
            .reset_index()
        )

        ingredient.columns = [
            "Ingredient",
            "Count"
        ]

        if len(ingredient) > 0:

            ingredient_top = ingredient.head(10)

            fig4 = px.bar(
                ingredient_top,
                x="Ingredient",
                y="Count",
                text="Count",
                title="Top 10 Ingredients"
            )

            fig4.update_traces(
                marker_color=bar_color,
                textfont_color=dark_font
            )

            fig4.update_layout(
                paper_bgcolor="#ffffff",
                plot_bgcolor="#ffffff",
                font=dict(
                    color=dark_font,
                    family="Segoe UI"
                ),
                title=dict(
                    font=dict(
                        color=dark_font,
                        size=20
                    )
                ),
                xaxis=dict(
                    title=dict(
                        text="Ingredient",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    tickangle=-35,
                    gridcolor=grid_color
                ),
                yaxis=dict(
                    title=dict(
                        text="Count",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    gridcolor=grid_color
                ),
                margin=dict(
                    b=130
                )
            )

            st.plotly_chart(
                fig4,
                use_container_width=True
            )

    # =====================================================
    # SKIN TONE
    # =====================================================

    if "skin_tone" in data.columns:

        tone_data = (
            data["skin_tone"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        tone_data = tone_data[
            ~tone_data.str.lower().isin(
                [
                    "",
                    "none",
                    "not available",
                    "nan"
                ]
            )
        ]

        tone_chart = (
            tone_data
            .value_counts()
            .reset_index()
        )

        tone_chart.columns = [
            "Skin Tone",
            "Products"
        ]

        if len(tone_chart) > 0:

            fig5 = px.bar(
                tone_chart,
                x="Skin Tone",
                y="Products",
                text="Products",
                title="Products By Skin Tone"
            )

            fig5.update_traces(
                marker_color=bar_color,
                textfont_color=dark_font
            )

            fig5.update_layout(
                paper_bgcolor="#ffffff",
                plot_bgcolor="#ffffff",
                font=dict(
                    color=dark_font,
                    family="Segoe UI"
                ),
                title=dict(
                    font=dict(
                        color=dark_font,
                        size=20
                    )
                ),
                xaxis=dict(
                    title=dict(
                        text="Skin Tone",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    tickangle=-25,
                    gridcolor=grid_color
                ),
                yaxis=dict(
                    title=dict(
                        text="Products",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    gridcolor=grid_color
                ),
                margin=dict(
                    b=110
                )
            )

            st.plotly_chart(
                fig5,
                use_container_width=True
            )

    # =====================================================
    # SKIN CONCERN
    # =====================================================

    if "skin_concern" in data.columns:

        concern_data = (
            data["skin_concern"]
            .astype(str)
            .str.split(",")
            .explode()
            .str.strip()
        )

        concern_data = concern_data[
            ~concern_data.str.lower().isin(
                [
                    "",
                    "none",
                    "not available",
                    "nan"
                ]
            )
        ]

        concern_chart = (
            concern_data
            .value_counts()
            .reset_index()
        )

        concern_chart.columns = [
            "Skin Concern",
            "Products"
        ]

        if len(concern_chart) > 0:

            concern_top = concern_chart.head(15)

            fig6 = px.bar(
                concern_top,
                x="Skin Concern",
                y="Products",
                text="Products",
                title="Products By Skin Concern"
            )

            fig6.update_traces(
                marker_color=bar_color,
                textfont_color=dark_font
            )

            fig6.update_layout(
                paper_bgcolor="#ffffff",
                plot_bgcolor="#ffffff",
                font=dict(
                    color=dark_font,
                    family="Segoe UI"
                ),
                title=dict(
                    font=dict(
                        color=dark_font,
                        size=20
                    )
                ),
                xaxis=dict(
                    title=dict(
                        text="Skin Concern",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    tickangle=-40,
                    gridcolor=grid_color
                ),
                yaxis=dict(
                    title=dict(
                        text="Products",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    gridcolor=grid_color
                ),
                margin=dict(
                    b=140
                )
            )

            st.plotly_chart(
                fig6,
                use_container_width=True
            )

    # =====================================================
    # SOAP ANALYSIS
    # =====================================================

    if (
        selected_category == "Soap"
        and "soap_usage" in data.columns
    ):

        soap_chart = (
            data["soap_usage"]
            .astype(str)
            .value_counts()
            .reset_index()
        )

        soap_chart.columns = [
            "Soap Usage",
            "Products"
        ]

        if len(soap_chart) > 0:

            fig7 = px.bar(
                soap_chart,
                x="Soap Usage",
                y="Products",
                text="Products",
                title="Soap Usage Analysis"
            )

            fig7.update_traces(
                marker_color=bar_color,
                textfont_color=dark_font
            )

            fig7.update_layout(
                paper_bgcolor="#ffffff",
                plot_bgcolor="#ffffff",
                font=dict(
                    color=dark_font,
                    family="Segoe UI"
                ),
                title=dict(
                    font=dict(
                        color=dark_font,
                        size=20
                    )
                ),
                xaxis=dict(
                    title=dict(
                        text="Soap Usage",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    gridcolor=grid_color
                ),
                yaxis=dict(
                    title=dict(
                        text="Products",
                        font=dict(
                            color=dark_font,
                            size=15
                        )
                    ),
                    tickfont=dict(
                        color=dark_font,
                        size=12
                    ),
                    gridcolor=grid_color
                )
            )

            st.plotly_chart(
                fig7,
                use_container_width=True
            )

# =========================================================
# FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div class="footer">

        💄 <strong>SkinCare Market Intelligence</strong><br>

        Indian Cosmetics Market Analysis<br><br>

        © 2026 <strong>Payal</strong> — All Rights Reserved

    </div>
    """,
    unsafe_allow_html=True
)