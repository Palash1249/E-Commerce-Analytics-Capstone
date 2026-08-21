import os
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

# ============================================================
# E-COMMERCE ANALYTICS CAPSTONE
# Production-style Streamlit Dashboard
# ============================================================

st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------- Styling --------------------
st.markdown(
    """
    <style>
        /* Main dashboard */
        .block-container {
            padding-top: 1.35rem;
            padding-bottom: 2rem;
            max-width: 1500px;
        }

        [data-testid="stHeader"] {
            display: none;
        }

        .dashboard-title {
            font-size: 2.15rem;
            font-weight: 750;
            letter-spacing: -0.02em;
            margin-bottom: 0.1rem;
        }

        .dashboard-subtitle {
            color: #94a3b8;
            font-size: 0.95rem;
            margin-bottom: 1.2rem;
        }

        [data-testid="stMetric"] {
            background: rgba(255,255,255,0.035);
            border: 1px solid rgba(148,163,184,0.20);
            border-radius: 12px;
            padding: 13px 15px;
        }

        [data-testid="stMetricLabel"] {
            font-size: 0.84rem;
            color: #cbd5e1;
        }

        [data-testid="stMetricValue"] {
            font-size: 1.62rem;
            font-weight: 700;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #171a20 0%, #12151a 100%);
            border-right: 1px solid rgba(148,163,184,0.16);
        }

        section[data-testid="stSidebar"] > div {
            padding: 1.15rem 1rem 1rem 1rem;
        }

        section[data-testid="stSidebar"] ::-webkit-scrollbar {
            width: 7px;
        }

        section[data-testid="stSidebar"] ::-webkit-scrollbar-track {
            background: transparent;
        }

        section[data-testid="stSidebar"] ::-webkit-scrollbar-thumb {
            background: #374151;
            border-radius: 10px;
        }

        .sidebar-brand {
            padding: 0.2rem 0.2rem 0.9rem 0.2rem;
        }

        .sidebar-brand-title {
            font-size: 1.22rem;
            font-weight: 750;
            line-height: 1.12;
            letter-spacing: -0.01em;
        }

        .sidebar-brand-subtitle {
            margin-top: 0.45rem;
            color: #8f99a8;
            font-size: 0.76rem;
            line-height: 1.35;
        }

        .sidebar-section {
            margin-top: 0.75rem;
            margin-bottom: 0.45rem;
            color: #f1f5f9;
            font-size: 0.84rem;
            font-weight: 700;
            letter-spacing: 0.02em;
        }

        .sidebar-caption {
            color: #788394;
            font-size: 0.70rem;
            line-height: 1.45;
            padding-top: 0.35rem;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] {
            gap: 0.25rem;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label {
            border-radius: 8px;
            padding: 0.42rem 0.55rem;
            transition: background 0.15s ease, color 0.15s ease;
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
            background: rgba(96,165,250,0.08);
        }

        section[data-testid="stSidebar"] div[role="radiogroup"] label[data-checked="true"] {
            background: rgba(59,130,246,0.13);
        }

        section[data-testid="stSidebar"] [data-baseweb="select"] > div {
            background: #0f1217;
            border: 1px solid #303744;
            border-radius: 8px;
            min-height: 40px;
        }

        section[data-testid="stSidebar"] [data-baseweb="select"] > div:hover {
            border-color: #60a5fa;
        }

        section[data-testid="stSidebar"] label {
            color: #cbd5e1;
            font-size: 0.78rem;
            font-weight: 600;
        }

        section[data-testid="stSidebar"] hr {
            border-color: rgba(148,163,184,0.12);
            margin: 0.85rem 0;
        }

        .insight-card {
            border: 1px solid rgba(148,163,184,0.20);
            border-radius: 10px;
            padding: 14px;
            min-height: 88px;
            background: rgba(255,255,255,0.025);
        }

        .insight-label {
            color: #94a3b8;
            font-size: 0.8rem;
            margin-bottom: 5px;
        }

        .insight-value {
            font-size: 1.05rem;
            font-weight: 650;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# -------------------- Data --------------------
@st.cache_data
def load_data():
    candidates = [
        "data/processed/ecommerce_cleaned.csv",
        os.path.join(os.path.dirname(__file__), "data", "processed", "ecommerce_cleaned.csv"),
        "ecommerce_cleaned.csv",
    ]
    for path in candidates:
        if os.path.exists(path):
            data = pd.read_csv(path)
            data["order_date"] = pd.to_datetime(data["order_date"], errors="coerce")
            data["year"] = data["order_date"].dt.year.astype("Int64")
            data["month_year_date"] = data["order_date"].dt.to_period("M").dt.to_timestamp()
            return data
    raise FileNotFoundError(
        "ecommerce_cleaned.csv was not found. "
        "Expected it at data/processed/ecommerce_cleaned.csv."
    )

df = load_data()

# -------------------- Helpers --------------------
def money(x):
    return f"₹{x / 1_000_000:.2f}M"

def money_full(x):
    return f"₹{x:,.0f}"

def metric_values(data):
    sales = data["sales"].sum()
    profit = data["profit"].sum()
    orders = data["order_id"].nunique()
    customers = data["customer_name"].nunique()
    quantity = data["quantity"].sum()
    aov = sales / orders if orders else 0
    margin = profit / sales * 100 if sales else 0
    return sales, profit, orders, customers, quantity, aov, margin

def base_layout(fig, height=360):
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=55, b=10),
        legend_title_text="",
        hovermode="x unified",
    )
    return fig

# -------------------- Sidebar --------------------
st.sidebar.markdown(
    """
    <div class="sidebar-brand">
        <div class="sidebar-brand-title">🛒 E-Commerce<br>Analytics</div>
        <div class="sidebar-brand-subtitle">Capstone Business Intelligence Dashboard</div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.markdown('<div class="sidebar-section">DASHBOARD</div>', unsafe_allow_html=True)

page = st.sidebar.radio(
    "Dashboard",
    ["Executive Overview", "Product & Sales", "Customer Analytics"],
    label_visibility="collapsed",
)

st.sidebar.divider()
st.sidebar.markdown('<div class="sidebar-section">FILTERS</div>', unsafe_allow_html=True)

year_options = sorted(df["year"].dropna().astype(int).unique().tolist())
category_options = sorted(df["category"].dropna().unique().tolist())
region_options = sorted(df["region"].dropna().unique().tolist())
payment_options = sorted(df["payment_mode"].dropna().unique().tolist())

selected_year = st.sidebar.selectbox("Year", ["All"] + year_options)
selected_category = st.sidebar.selectbox("Category", ["All"] + category_options)
selected_region = st.sidebar.selectbox("Region", ["All"] + region_options)
selected_payment = st.sidebar.selectbox("Payment Mode", ["All"] + payment_options)

filtered = df.copy()

if selected_year != "All":
    filtered = filtered[filtered["year"] == selected_year]
if selected_category != "All":
    filtered = filtered[filtered["category"] == selected_category]
if selected_region != "All":
    filtered = filtered[filtered["region"] == selected_region]
if selected_payment != "All":
    filtered = filtered[filtered["payment_mode"] == selected_payment]

if filtered.empty:
    st.warning("No records match the selected filters. Please broaden your selections.")
    st.stop()

# -------------------- Header --------------------
st.markdown(
    '<div class="dashboard-title">🛒 E-Commerce Analytics Dashboard</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="dashboard-subtitle">Sales • Profitability • Products • Customers</div>',
    unsafe_allow_html=True,
)

# ============================================================
# PAGE 1 — EXECUTIVE OVERVIEW
# ============================================================
if page == "Executive Overview":

    st.subheader("Executive Overview")

    sales, profit, orders, customers, quantity, aov, margin = metric_values(filtered)

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Total Sales", money(sales))
    c2.metric("Total Profit", money(profit))
    c3.metric("Total Orders", f"{orders:,}")
    c4.metric("Total Customers", f"{customers:,}")
    c5.metric("Average Order Value", money(aov))

    monthly = (
        filtered.groupby("month_year_date", as_index=False)
        .agg(Sales=("sales", "sum"), Profit=("profit", "sum"))
        .sort_values("month_year_date")
    )

    fig = px.line(
        monthly,
        x="month_year_date",
        y=["Sales", "Profit"],
        markers=True,
        title="Monthly Sales & Profit Trend",
        labels={"month_year_date": "Month", "value": "Amount"},
    )
    fig.update_traces(line=dict(width=2.5))
    fig.update_layout(yaxis_tickformat="~s")
    st.plotly_chart(base_layout(fig, 380), use_container_width=True)

    c1, c2 = st.columns(2)

    category = (
        filtered.groupby("category", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=True)
    )
    with c1:
        fig = px.bar(
            category,
            x="sales",
            y="category",
            orientation="h",
            title="Sales by Category",
            labels={"sales": "Sales", "category": "Category"},
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(base_layout(fig, 330), use_container_width=True)

    region = (
        filtered.groupby("region", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=True)
    )
    with c2:
        fig = px.bar(
            region,
            x="sales",
            y="region",
            orientation="h",
            title="Sales by Region",
            labels={"sales": "Sales", "region": "Region"},
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(base_layout(fig, 330), use_container_width=True)

    st.subheader("Business Snapshot")
    best_category = filtered.groupby("category")["sales"].sum().idxmax()
    best_region = filtered.groupby("region")["sales"].sum().idxmax()
    best_product = filtered.groupby("product_name")["sales"].sum().idxmax()

    i1, i2, i3 = st.columns(3)
    i1.markdown(
        f'<div class="insight-card"><div class="insight-label">TOP CATEGORY</div>'
        f'<div class="insight-value">{best_category}</div></div>',
        unsafe_allow_html=True,
    )
    i2.markdown(
        f'<div class="insight-card"><div class="insight-label">TOP REGION</div>'
        f'<div class="insight-value">{best_region}</div></div>',
        unsafe_allow_html=True,
    )
    i3.markdown(
        f'<div class="insight-card"><div class="insight-label">TOP PRODUCT</div>'
        f'<div class="insight-value">{best_product}</div></div>',
        unsafe_allow_html=True,
    )

# ============================================================
# PAGE 2 — PRODUCT & SALES
# ============================================================
elif page == "Product & Sales":

    st.subheader("Product & Sales Analysis")

    sales, profit, orders, customers, quantity, aov, margin = metric_values(filtered)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Sales", money(sales))
    c2.metric("Total Profit", money(profit))
    c3.metric("Total Quantity", f"{quantity:,}")
    c4.metric("Profit Margin", f"{margin:.2f}%")

    product = (
        filtered.groupby(["product_name", "category"], as_index=False)
        .agg(Sales=("sales", "sum"), Profit=("profit", "sum"))
    )

    c1, c2 = st.columns(2)

    with c1:
        top10 = product.nlargest(10, "Sales").sort_values("Sales", ascending=True)
        fig = px.bar(
            top10,
            x="Sales",
            y="product_name",
            orientation="h",
            title="Top 10 Products by Sales",
            labels={"product_name": "Product"},
            hover_data=["category", "Profit"],
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(base_layout(fig, 390), use_container_width=True)

    with c2:
        bottom10 = product.nsmallest(10, "Sales").sort_values("Sales", ascending=True)
        fig = px.bar(
            bottom10,
            x="Sales",
            y="product_name",
            orientation="h",
            title="Bottom 10 Products by Sales",
            labels={"product_name": "Product"},
            hover_data=["category", "Profit"],
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(base_layout(fig, 390), use_container_width=True)

    c3, c4 = st.columns(2)

    with c3:
        category_profit = (
            filtered.groupby("category", as_index=False)["profit"]
            .sum()
            .sort_values("profit", ascending=True)
        )
        fig = px.bar(
            category_profit,
            x="profit",
            y="category",
            orientation="h",
            title="Profit by Category",
            labels={"profit": "Profit", "category": "Category"},
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(base_layout(fig, 330), use_container_width=True)

    with c4:
        monthly = (
            filtered.groupby("month_year_date", as_index=False)
            .agg(Sales=("sales", "sum"), Profit=("profit", "sum"))
            .sort_values("month_year_date")
        )
        fig = px.line(
            monthly,
            x="month_year_date",
            y=["Sales", "Profit"],
            markers=True,
            title="Monthly Sales & Profit",
            labels={"month_year_date": "Month", "value": "Amount"},
        )
        st.plotly_chart(base_layout(fig, 330), use_container_width=True)

    st.subheader("Sub-Category Performance")

    sub = (
        filtered.groupby(["category", "sub_category"], as_index=False)
        .agg(
            Sales=("sales", "sum"),
            Profit=("profit", "sum"),
            Quantity=("quantity", "sum"),
        )
    )
    sub["Profit Margin %"] = np.where(
        sub["Sales"] != 0,
        sub["Profit"] / sub["Sales"] * 100,
        0,
    )
    sub = sub.sort_values("Sales", ascending=False)
    st.dataframe(
        sub.style.format(
            {"Sales": "₹{:,.0f}", "Profit": "₹{:,.0f}", "Profit Margin %": "{:.2f}%"}
        ),
        use_container_width=True,
        hide_index=True,
    )

# ============================================================
# PAGE 3 — CUSTOMER ANALYTICS
# ============================================================
else:

    st.subheader("Customer Analytics")

    sales, profit, orders, customers, quantity, aov, margin = metric_values(filtered)

    sales_per_customer = sales / customers if customers else 0
    orders_per_customer = orders / customers if customers else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Customers", f"{customers:,}")
    c2.metric("Sales per Customer", money(sales_per_customer))
    c3.metric("Orders per Customer", f"{orders_per_customer:.2f}")
    c4.metric("Average Order Value", money(aov))

    customer = (
        filtered.groupby("customer_name", as_index=False)
        .agg(
            Sales=("sales", "sum"),
            Profit=("profit", "sum"),
            Orders=("order_id", "nunique"),
            Quantity=("quantity", "sum"),
        )
    )

    c1, c2 = st.columns(2)

    with c1:
        top_customers = customer.nlargest(10, "Sales").sort_values("Sales", ascending=True)
        fig = px.bar(
            top_customers,
            x="Sales",
            y="customer_name",
            orientation="h",
            title="Top 10 Customers by Sales",
            labels={"customer_name": "Customer"},
            hover_data=["Profit", "Orders"],
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(base_layout(fig, 390), use_container_width=True)

    with c2:
        fig = px.scatter(
            customer,
            x="Orders",
            y="Sales",
            size="Profit",
            hover_name="customer_name",
            title="Customer Revenue vs Orders",
            labels={"Orders": "Orders", "Sales": "Sales"},
        )
        st.plotly_chart(base_layout(fig, 390), use_container_width=True)

    c3, c4 = st.columns(2)

    with c3:
        region_customer = (
            filtered.groupby("region")["customer_name"]
            .nunique()
            .reset_index(name="Customers")
            .sort_values("Customers", ascending=True)
        )
        fig = px.bar(
            region_customer,
            x="Customers",
            y="region",
            orientation="h",
            title="Customers by Region",
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(base_layout(fig, 330), use_container_width=True)

    with c4:
        payment = (
            filtered.groupby("payment_mode")["order_id"]
            .nunique()
            .reset_index(name="Orders")
            .sort_values("Orders", ascending=False)
        )
        fig = px.pie(
            payment,
            names="payment_mode",
            values="Orders",
            title="Orders by Payment Method",
            hole=0.45,
        )
        st.plotly_chart(base_layout(fig, 330), use_container_width=True)

    st.subheader("Top Customer Details")
    top_table = customer.nlargest(20, "Sales").copy()
    st.dataframe(
        top_table.style.format(
            {"Sales": "₹{:,.0f}", "Profit": "₹{:,.0f}"}
        ),
        use_container_width=True,
        hide_index=True,
    )

st.sidebar.divider()
st.sidebar.markdown(
    """
    <div class="sidebar-caption">
        <b>E-Commerce Analytics Capstone</b><br>
        Python • SQL • Streamlit<br><br>
        Interactive business intelligence dashboard
    </div>
    """,
    unsafe_allow_html=True,
)
