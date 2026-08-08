import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="UK Online Retail II | Data Analysis",
    page_icon="🛍️",
    layout="wide"
)


# =========================================================
# LOAD DATA
# =========================================================

BASE_DIR = Path(__file__).parent

DATA_FILE = BASE_DIR / "online_retail_II_cleaned.csv.gz"


@st.cache_data
def load_data():

    df = pd.read_csv(DATA_FILE)

    # Convert InvoiceDate to datetime
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

    # Calculate Revenue
    df["Revenue"] = df["Quantity"] * df["Price"]

    return df


df = load_data()


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("🛍️ UK Online Retail II")

st.sidebar.markdown(
    """
    ### Dashboard Sections

    📈 Revenue Analysis  
    🛍️ Product Analysis  
    👥 Customer Analysis  
    🌍 Country Analysis
    """
)

st.sidebar.markdown("---")

st.sidebar.write(
    "Interactive dashboard for the UK Online Retail II dataset."
)


# =========================================================
# TITLE
# =========================================================

st.title("🛍️ UK Online Retail II | Data Analysis")

st.markdown(
    """
    **E-Commerce Sales Dashboard**

    This dashboard explores revenue, products, customers,
    countries and monthly sales trends.
    """
)

st.markdown("---")


# =========================================================
# KEY METRICS
# =========================================================

total_revenue = df["Revenue"].sum()

total_quantity = df["Quantity"].sum()

unique_invoices = df["Invoice"].nunique()

unique_customers = df["Customer ID"].nunique()

countries = df["Country"].nunique()


col1, col2, col3, col4, col5 = st.columns(5)


col1.metric(
    "💰 Total Revenue",
    f"£{total_revenue:,.0f}"
)

col2.metric(
    "📦 Quantity Sold",
    f"{total_quantity:,.0f}"
)

col3.metric(
    "🧾 Unique Invoices",
    f"{unique_invoices:,}"
)

col4.metric(
    "👥 Customers",
    f"{unique_customers:,}"
)

col5.metric(
    "🌍 Countries",
    f"{countries}"
)


st.markdown("---")


# =========================================================
# KEY INSIGHTS
# =========================================================

st.header("💡 Key Insights")


# UK Revenue
uk_revenue = df.loc[
    df["Country"] == "United Kingdom",
    "Revenue"
].sum()

uk_percentage = (
    uk_revenue / total_revenue * 100
)


# Top Product
product_revenue = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

product_revenue = product_revenue.dropna()

top_product = product_revenue.index[0]

top_product_revenue = product_revenue.iloc[0]


# Monthly Revenue
df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_revenue = (
    df.groupby("Month")["Revenue"]
    .sum()
)


highest_month = monthly_revenue.idxmax()

highest_month_revenue = monthly_revenue.max()


lowest_month = monthly_revenue.idxmin()

lowest_month_revenue = monthly_revenue.min()


# Display insights

insight1, insight2, insight3 = st.columns(3)


with insight1:

    st.subheader("🇬🇧 UK Market")

    st.metric(
        "UK Revenue Share",
        f"{uk_percentage:.1f}%"
    )

    st.write(
        f"UK Revenue: £{uk_revenue:,.0f}"
    )


with insight2:

    st.subheader("📈 Best Month")

    st.write(
        highest_month.strftime("%B %Y")
    )

    st.metric(
        "Revenue",
        f"£{highest_month_revenue:,.0f}"
    )


with insight3:

    st.subheader("🏆 Top Product")

    st.write(top_product)

    st.metric(
        "Revenue",
        f"£{top_product_revenue:,.0f}"
    )


st.markdown("---")


# =========================================================
# TABS
# =========================================================

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "📈 Revenue",
        "🛍️ Products",
        "👥 Customers",
        "🌍 Countries"
    ]
)


# =========================================================
# TAB 1 - REVENUE ANALYSIS
# =========================================================

with tab1:

    st.header("📈 Revenue Analysis")


    # -----------------------------------------
    # Monthly Revenue
    # -----------------------------------------

    st.subheader("Monthly Revenue Trend")


    monthly_plot = monthly_revenue.reset_index()

    monthly_plot["Month"] = (
        monthly_plot["Month"]
        .astype(str)
    )


    fig_month = px.line(
        monthly_plot,
        x="Month",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend"
    )


    fig_month.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue (£)"
    )


    st.plotly_chart(
        fig_month,
        use_container_width=True
    )


    # -----------------------------------------
    # Highest / Lowest Month
    # -----------------------------------------

    col1, col2 = st.columns(2)


    with col1:

        st.subheader("📈 Highest Revenue Month")

        st.write(
            highest_month.strftime("%B %Y")
        )

        st.metric(
            "Revenue",
            f"£{highest_month_revenue:,.0f}"
        )


    with col2:

        st.subheader("📉 Lowest Revenue Month")

        st.write(
            lowest_month.strftime("%B %Y")
        )

        st.metric(
            "Revenue",
            f"£{lowest_month_revenue:,.0f}"
        )


    # -----------------------------------------
    # Top Countries by Revenue
    # -----------------------------------------

    st.subheader("🌍 Top 10 Countries by Revenue")


    country_revenue = (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )


    fig_country = px.bar(
        country_revenue,
        x=country_revenue.values,
        y=country_revenue.index,
        orientation="h",
        title="Top 10 Countries by Revenue"
    )


    fig_country.update_layout(
        xaxis_title="Revenue (£)",
        yaxis_title="Country"
    )


    st.plotly_chart(
        fig_country,
        use_container_width=True
    )


# =========================================================
# TAB 2 - PRODUCT ANALYSIS
# =========================================================

with tab2:

    st.header("🛍️ Product Analysis")


    # -----------------------------------------
    # Top Products by Revenue
    # -----------------------------------------

    st.subheader("🏆 Top 10 Products by Revenue")


    top_products_revenue = (
        df.groupby("Description")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )


    fig_products_revenue = px.bar(
        top_products_revenue,
        x=top_products_revenue.values,
        y=top_products_revenue.index,
        orientation="h",
        title="Top 10 Products by Revenue"
    )


    fig_products_revenue.update_layout(
        xaxis_title="Revenue (£)",
        yaxis_title="Product"
    )


    st.plotly_chart(
        fig_products_revenue,
        use_container_width=True
    )


    # -----------------------------------------
    # Top Products by Quantity
    # -----------------------------------------

    st.subheader("📦 Top 10 Products by Quantity Sold")


    top_products_quantity = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .sort_values()
    )


    fig_products_quantity = px.bar(
        top_products_quantity,
        x=top_products_quantity.values,
        y=top_products_quantity.index,
        orientation="h",
        title="Top 10 Products by Quantity Sold"
    )


    fig_products_quantity.update_layout(
        xaxis_title="Quantity Sold",
        yaxis_title="Product"
    )


    st.plotly_chart(
        fig_products_quantity,
        use_container_width=True
    )


# =========================================================
# TAB 3 - CUSTOMER ANALYSIS
# =========================================================

with tab3:

    st.header("👥 Customer Analysis")


    # -----------------------------------------
    # Customer Revenue
    # -----------------------------------------

    customer_revenue = (
        df.groupby("Customer ID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )


    st.subheader("💰 Top 10 Customers by Revenue")


    top_customers = (
        customer_revenue
        .head(10)
        .sort_values()
    )


    fig_customers = px.bar(
        top_customers,
        x=top_customers.values,
        y=top_customers.index.astype(str),
        orientation="h",
        title="Top 10 Customers by Revenue"
    )


    fig_customers.update_layout(
        xaxis_title="Revenue (£)",
        yaxis_title="Customer ID"
    )


    st.plotly_chart(
        fig_customers,
        use_container_width=True
    )


    # -----------------------------------------
    # Customer Metrics
    # -----------------------------------------

    total_customers = df["Customer ID"].nunique()


    customer_orders = (
        df.groupby("Customer ID")["Invoice"]
        .nunique()
    )


    repeat_customers = (
        (customer_orders > 1)
        .sum()
    )


    one_time_customers = (
        (customer_orders == 1)
        .sum()
    )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Total Customers",
            f"{total_customers:,}"
        )


    with col2:

        st.metric(
            "Repeat Customers",
            f"{repeat_customers:,}"
        )


    with col3:

        st.metric(
            "One-Time Customers",
            f"{one_time_customers:,}"
        )


    # -----------------------------------------
    # Top 10 Customer Share
    # -----------------------------------------

    top10_customer_revenue = (
        customer_revenue
        .head(10)
        .sum()
    )


    top10_share = (
        top10_customer_revenue /
        total_revenue * 100
    )


    st.subheader("📊 Top 10 Customers Revenue Share")


    st.metric(
        "Top 10 Customer Share",
        f"{top10_share:.2f}%"
    )


# =========================================================
# TAB 4 - COUNTRY ANALYSIS
# =========================================================

with tab4:

    st.header("🌍 Country Analysis")


    # Country revenue
    country_table = (
        df.groupby("Country")
        .agg(
            Revenue=("Revenue", "sum"),
            Quantity=("Quantity", "sum"),
            Transactions=("Invoice", "nunique")
        )
        .sort_values(
            "Revenue",
            ascending=False
        )
    )


    st.subheader("🌍 Country Performance")


    st.dataframe(
        country_table.style.format(
            {
                "Revenue": "£{:,.2f}",
                "Quantity": "{:,.0f}",
                "Transactions": "{:,.0f}"
            }
        ),
        use_container_width=True
    )


# =========================================================
# DOWNLOAD DATA
# =========================================================

st.markdown("---")

st.header("📥 Download Filtered Data")


csv_data = df.to_csv(
    index=False
).encode("utf-8")


st.download_button(
    label="⬇️ Download CSV",
    data=csv_data,
    file_name="online_retail_II_dashboard_data.csv",
    mime="text/csv"
)


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "UK Online Retail II | Data Analysis Project"
)



st.sidebar.title("🛍️ UK Online Retail II")

st.sidebar.markdown("### Dashboard Filters")

# Country filter
countries = sorted(df["Country"].dropna().unique())

selected_country = st.sidebar.selectbox(
    "Select Country",
    ["All Countries"] + countries
)

# Apply country filter
if selected_country != "All Countries":
    filtered_df = df[df["Country"] == selected_country].copy()
else:
    filtered_df = df.copy()


# =========================================================
# TITLE
# =========================================================

st.title("🛍️ UK Online Retail II | Data Analysis")

st.markdown(
    """
    Interactive dashboard for analyzing sales, products,
    customers, countries and revenue trends.
    """
)

st.markdown("---")


# =========================================================
# KEY METRICS
# =========================================================

total_revenue = filtered_df["Revenue"].sum()

total_quantity = filtered_df["Quantity"].sum()

unique_invoices = filtered_df["Invoice"].nunique()

unique_customers = filtered_df["Customer ID"].nunique()

countries_count = filtered_df["Country"].nunique()


col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "💰 Total Revenue",
    f"£{total_revenue:,.0f}"
)

col2.metric(
    "📦 Quantity Sold",
    f"{total_quantity:,.0f}"
)

col3.metric(
    "🧾 Invoices",
    f"{unique_invoices:,}"
)

col4.metric(
    "👥 Customers",
    f"{unique_customers:,}"
)

col5.metric(
    "🌍 Countries",
    f"{countries_count:,}"
)


st.markdown("---")


# =========================================================
# KEY INSIGHTS
# =========================================================

st.subheader("💡 Key Insights")

col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        """
        🇬🇧 **UK Market**

        The United Kingdom generates approximately
        **85.0% of total filtered revenue**.
        """
    )

with col2:
    st.success(
        """
        📈 **Best Month**

        **November 2011**

        Revenue: **£1,503,867**
        """
    )

with col3:
    st.warning(
        """
        🏆 **Top Product**

        **REGENCY CAKESTAND 3 TIER**

        Revenue: **£330,590**
        """
    )


# =========================================================
# TABS
# =========================================================

tab1, tab2, tab3 = st.tabs(
    [
        "📈 Revenue Analysis",
        "🛍️ Product Analysis",
        "👥 Customer Analysis"
    ]
)


# =========================================================
# TAB 1 - REVENUE
# =========================================================

with tab1:

    st.header("📈 Revenue Analysis")

    # -------------------------
    # Revenue by Country
    # -------------------------

    country_revenue = (
        filtered_df
        .groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig_country = px.bar(
        country_revenue,
        x="Revenue",
        y="Country",
        orientation="h",
        title="Top 10 Countries by Revenue"
    )

    fig_country.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig_country,
        use_container_width=True
    )


    # -------------------------
    # Monthly Revenue
    # -------------------------

    monthly_revenue = (
        filtered_df
        .set_index("InvoiceDate")
        .resample("ME")["Revenue"]
        .sum()
        .reset_index()
    )

    fig_monthly = px.line(
        monthly_revenue,
        x="InvoiceDate",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend"
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )


    # -------------------------
    # Highest / Lowest Month
    # -------------------------

    highest_month = monthly_revenue.loc[
        monthly_revenue["Revenue"].idxmax()
    ]

    lowest_month = monthly_revenue.loc[
        monthly_revenue["Revenue"].idxmin()
    ]

    col1, col2 = st.columns(2)

    with col1:
        st.success(
            f"""
            📈 **Highest Revenue Month**

            {highest_month["InvoiceDate"].strftime("%B %Y")}

            **£{highest_month["Revenue"]:,.0f}**
            """
        )

    with col2:
        st.error(
            f"""
            📉 **Lowest Revenue Month**

            {lowest_month["InvoiceDate"].strftime("%B %Y")}

            **£{lowest_month["Revenue"]:,.0f}**
            """
        )


# =========================================================
# TAB 2 - PRODUCTS
# =========================================================

with tab2:

    st.header("🛍️ Product Analysis")

    # -------------------------
    # Top Products by Revenue
    # -------------------------

    top_products_revenue = (
        filtered_df
        .groupby("Description")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    top_products_revenue = top_products_revenue[
        top_products_revenue["Description"].notna()
    ]

    fig_products_revenue = px.bar(
        top_products_revenue,
        x="Revenue",
        y="Description",
        orientation="h",
        title="Top 10 Products by Revenue"
    )

    fig_products_revenue.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig_products_revenue,
        use_container_width=True
    )


    # -------------------------
    # Top Products by Quantity
    # -------------------------

    top_products_quantity = (
        filtered_df
        .groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    top_products_quantity = top_products_quantity[
        top_products_quantity["Description"].notna()
    ]

    fig_products_quantity = px.bar(
        top_products_quantity,
        x="Quantity",
        y="Description",
        orientation="h",
        title="Top 10 Products by Quantity Sold"
    )

    fig_products_quantity.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig_products_quantity,
        use_container_width=True
    )


# =========================================================
# TAB 3 - CUSTOMERS
# =========================================================

with tab3:

    st.header("👥 Customer Analysis")

    # -------------------------
    # Top Customers
    # -------------------------

    top_customers = (
        filtered_df
        .dropna(subset=["Customer ID"])
        .groupby("Customer ID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig_customers = px.bar(
        top_customers,
        x="Revenue",
        y="Customer ID",
        orientation="h",
        title="Top 10 Customers by Revenue"
    )

    fig_customers.update_layout(
        yaxis={"categoryorder": "total ascending"}
    )

    st.plotly_chart(
        fig_customers,
        use_container_width=True
    )


    # -------------------------
    # Customer Statistics
    # -------------------------

    customer_orders = (
        filtered_df
        .dropna(subset=["Customer ID"])
        .groupby("Customer ID")["Invoice"]
        .nunique()
    )

    repeat_customers = (customer_orders > 1).sum()

    one_time_customers = (customer_orders == 1).sum()

    total_customers = customer_orders.count()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "👥 Total Customers",
        f"{total_customers:,}"
    )

    col2.metric(
        "🔁 Repeat Customers",
        f"{repeat_customers:,}"
    )

    col3.metric(
        "1️⃣ One-Time Customers",
        f"{one_time_customers:,}"
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "UK Online Retail II | Data Analysis Project"
)