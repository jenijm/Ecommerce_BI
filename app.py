
import os
import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from dotenv import load_dotenv

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="E-Commerce BI",
    page_icon="🛒",
    layout="wide"
)

load_dotenv()

# --------------------------------
# 2. DATABASE CONNECTION
# --------------------------------

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# --------------------------------
# 3. LOAD DATA
# --------------------------------

@st.cache_data(ttl=60)
def load_data():

    monthly = pd.read_sql(
        "SELECT * FROM vw_monthly_sales ORDER BY order_month",
        engine
    )

    products = pd.read_sql(
        "SELECT * FROM vw_product_performance",
        engine
    )

    details = pd.read_sql(
        "SELECT * FROM vw_paid_order_details",
        engine
    )

    monthly["order_month"] = pd.to_datetime(
        monthly["order_month"].astype(str) + "-01"
    )

    details["simulated_order_date"] = pd.to_datetime(
        details["simulated_order_date"]
    )

    customers = pd.read_sql(
    "SELECT * FROM vw_customer_analytics",
    engine
)

    return monthly, products, details, customers


try:
    monthly, products, details, customers = load_data()

except Exception as e:
    st.error(f"Database error: {e}")
    st.stop()

# --------------------------------
# 4. SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.title("🛒 E-Commerce BI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Executive Overview",
        "Product Performance",
        "Customer Analytics"
    ]
)

st.sidebar.divider()

# --------------------------------
# 5. DATE FILTER
# --------------------------------

st.sidebar.subheader("Date Filter")

min_date = monthly["order_month"].min().date()
max_date = monthly["order_month"].max().date()

selected_dates = st.sidebar.date_input(
    "Select period",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:

    start_date, end_date = selected_dates

else:

    start_date = min_date
    end_date = max_date

# Include the entire ending month
filter_end_date = (
    pd.Timestamp(end_date) + pd.offsets.MonthEnd(0)
).date()

# --------------------------------
# 6. FILTER DATA
# --------------------------------

filtered_monthly = monthly[
    (monthly["order_month"].dt.date >= start_date) &
    (monthly["order_month"].dt.date <= filter_end_date)
]

filtered_details = details[
    (details["simulated_order_date"].dt.date >= start_date) &
    (details["simulated_order_date"].dt.date <= filter_end_date)
]

# --------------------------------
# 7. EXECUTIVE OVERVIEW
# --------------------------------

if page == "Executive Overview":

    st.title("Executive Sales Overview")

    st.caption(
        f"Sales Performance | {start_date} to {filter_end_date}"
    )

    st.divider()

    # --------------------------------
    # KPI CALCULATIONS
    # --------------------------------

    total_revenue = filtered_monthly["paid_revenue"].sum()

    total_orders = filtered_monthly["paid_orders"].sum()

    aov = (
        total_revenue / total_orders
        if total_orders > 0 else 0
    )

    total_products_sold = filtered_details["quantity"].sum()

    # --------------------------------
    # KPI CARDS
    # --------------------------------

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Paid Revenue",
        f"₹{total_revenue:,.0f}"
    )

    col2.metric(
        "Paid Orders",
        f"{total_orders:,.0f}"
    )

    col3.metric(
        "Average Order Value",
        f"₹{aov:,.2f}"
    )

    col4.metric(
        "Units Sold",
        f"{total_products_sold:,.0f}"
    )

    st.divider()

    # --------------------------------
    # MONTHLY REVENUE TREND
    # --------------------------------

    st.subheader("📈 Monthly Revenue Trend")

    fig = px.line(
        filtered_monthly,
        x="order_month",
        y="paid_revenue",
        markers=True,
        labels={
            "order_month": "Month",
            "paid_revenue": "Revenue (₹)"
        },
        title="Monthly Paid Revenue"
    )

    fig.update_layout(
        template="plotly_white",
        height=380
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # --------------------------------
    # CATEGORY PERFORMANCE
    # --------------------------------

    st.subheader("📊 Category Performance")

    category_sales = (
        filtered_details.groupby("category", as_index=False)
        .agg(
            revenue=("item_revenue", "sum"),
            units_sold=("quantity", "sum")
        )
    )

    col1, col2 = st.columns(2)

    with col1:

        category_chart = px.bar(
            category_sales,
            x="category",
            y="revenue",
            title="Revenue by Category",
            text_auto=".2s"
        )

        category_chart.update_layout(
            template="plotly_white",
            height=350
        )

        st.plotly_chart(
            category_chart,
            use_container_width=True
        )

    with col2:

        pie_chart = px.pie(
            category_sales,
            names="category",
            values="revenue",
            hole=0.45,
            title="Category Revenue Share"
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

    # --------------------------------
    # MONTHLY SALES DETAILS
    # --------------------------------

    st.subheader("📋 Monthly Sales Details")

    st.dataframe(
        filtered_monthly,
        use_container_width=True,
        hide_index=True
    )
    # --------------------------------
    # BUSINESS INSIGHTS
    # --------------------------------

    st.divider()

    st.subheader("💡 Key Business Insights")

    # 1. Highest revenue month
    if not filtered_monthly.empty:

        best_month = filtered_monthly.loc[
            filtered_monthly["paid_revenue"].idxmax()
        ]

        st.markdown(
            f"""
            **1. Best Revenue Month**

            {best_month['order_month'].strftime('%B %Y')} generated
            ₹{best_month['paid_revenue']:,.0f} in paid revenue.
            """
        )

    # 2. Best performing category
    if not filtered_details.empty:

        category_insights = (
            filtered_details.groupby("category")["item_revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        best_category = category_insights.index[0]
        best_category_revenue = category_insights.iloc[0]

        st.markdown(
            f"""
            **2. Best Performing Category**

            {best_category} generated the highest product revenue
            of ₹{best_category_revenue:,.0f}.
            """
        )

        # 3. Top product
        product_insights = (
            filtered_details.groupby("product_name")["item_revenue"]
            .sum()
            .sort_values(ascending=False)
        )

        best_product = product_insights.index[0]
        best_product_revenue = product_insights.iloc[0]

        st.markdown(
            f"""
            **3. Top Performing Product**

            {best_product} generated ₹{best_product_revenue:,.0f}
            in product revenue.
            """
        )

    # 4. Repeat customer analysis
    active_customers = (customers["total_orders"] > 0).sum()

    repeat_customers = (customers["total_orders"] > 1).sum()

    repeat_rate = (
        repeat_customers / active_customers * 100
        if active_customers > 0 else 0
    )

    st.markdown(
        f"""
        **4. Customer Retention**

        {repeat_rate:.2f}% of active paying customers made
        more than one purchase ({repeat_customers} out of
        {active_customers} customers).
        """
    )
    # --------------------------------
    # BUSINESS RECOMMENDATIONS
    # --------------------------------

    st.divider()

    st.subheader("🎯 Business Recommendations")

    st.markdown("""
    **1. Focus on Electronics**

    Electronics generates the highest category revenue.
    Maintain sufficient inventory and explore related product promotions.

    **2. Promote Top-Selling Products**

    Smart Fitness Watch is the highest-revenue product.
    Consider product bundles and targeted promotional campaigns.

    **3. Improve Customer Retention**

    Encourage one-time customers to purchase again through
    personalized offers and loyalty campaigns.

    **4. Investigate Monthly Sales Trends**

    November recorded the highest revenue.
    Analyse its product and category mix to identify factors
    that could be repeated in future campaigns.
    """)
    st.caption(
    "Data source: MySQL | WooCommerce test store | "
    "Revenue based on completed and processing order statuses. "
    "Order dates are simulated for portfolio analysis."
)

# --------------------------------
# 8. PRODUCT PERFORMANCE
# --------------------------------

elif page == "Product Performance":

    st.title("Product Performance Dashboard")

    st.caption(
        f"Product Sales Analysis | {start_date} to {filter_end_date}"
    )

    st.divider()

    # Aggregate product metrics for the selected period
    product_sales = (
        filtered_details.groupby(
            ["product_id", "product_name", "category"],
            as_index=False
        )
        .agg(
            units_sold=("quantity", "sum"),
            total_revenue=("item_revenue", "sum"),
            total_orders=("order_id", "nunique")
        )
    )

    if product_sales.empty:

        st.warning("No product sales found for the selected period.")

    else:

        # --------------------------------
        # PRODUCT KPI CARDS
        # --------------------------------

        total_product_revenue = product_sales["total_revenue"].sum()

        total_units = product_sales["units_sold"].sum()

        unique_products = product_sales["product_id"].nunique()

        best_product = product_sales.loc[
            product_sales["total_revenue"].idxmax(),
            "product_name"
        ]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Product Revenue",
            f"₹{total_product_revenue:,.0f}"
        )

        col2.metric(
            "Units Sold",
            f"{total_units:,.0f}"
        )

        col3.metric(
            "Products Sold",
            f"{unique_products}"
        )

        col4.metric(
            "Top Product",
            best_product
        )

        st.divider()

        # --------------------------------
        # TOP 5 PRODUCTS BY REVENUE
        # --------------------------------

        st.subheader("🏆 Top 5 Products by Revenue")

        top_products = product_sales.sort_values(
            "total_revenue",
            ascending=False
        ).head(5)

        fig = px.bar(
            top_products,
            x="product_name",
            y="total_revenue",
            color="category",
            text_auto=".2s",
            title="Top 5 Products by Revenue",
            labels={
                "product_name": "Product",
                "total_revenue": "Revenue (₹)"
            }
        )

        fig.update_layout(
            template="plotly_white",
            height=400
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # --------------------------------
        # CATEGORY REVENUE
        # --------------------------------

        st.subheader("📊 Category Revenue Analysis")

        category_sales = (
            product_sales.groupby("category", as_index=False)
            .agg(
                revenue=("total_revenue", "sum"),
                units_sold=("units_sold", "sum")
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            category_chart = px.bar(
                category_sales,
                x="category",
                y="revenue",
                title="Revenue by Category",
                text_auto=".2s"
            )

            category_chart.update_layout(
                template="plotly_white",
                height=350
            )

            st.plotly_chart(
                category_chart,
                use_container_width=True
            )

        with col2:

            category_pie = px.pie(
                category_sales,
                names="category",
                values="revenue",
                hole=0.45,
                title="Category Revenue Share"
            )

            st.plotly_chart(
                category_pie,
                use_container_width=True
            )

        # --------------------------------
        # UNITS SOLD BY PRODUCT
        # --------------------------------

        st.subheader("📦 Units Sold by Product")

        units_chart = px.bar(
            product_sales.sort_values(
                "units_sold",
                ascending=True
            ),
            x="units_sold",
            y="product_name",
            orientation="h",
            color="category",
            title="Product-wise Units Sold"
        )

        units_chart.update_layout(
            template="plotly_white",
            height=500
        )

        st.plotly_chart(
            units_chart,
            use_container_width=True
        )

        # --------------------------------
        # PRODUCT PERFORMANCE TABLE
        # --------------------------------

        st.subheader("📋 Product Performance Details")

        display_products = product_sales.sort_values(
            "total_revenue",
            ascending=False
        ).rename(
            columns={
                "product_id": "Product ID",
                "product_name": "Product Name",
                "category": "Category",
                "units_sold": "Units Sold",
                "total_revenue": "Revenue (₹)",
                "total_orders": "Orders"
            }
        )

        st.dataframe(
            display_products,
            use_container_width=True,
            hide_index=True
        )

    st.caption(
        "Data source: MySQL | WooCommerce test store | "
        "Synthetic test orders with simulated analytical dates."
    )
# --------------------------------
# 9. CUSTOMER ANALYTICS
# --------------------------------

elif page == "Customer Analytics":

    st.title("Customer Analytics Dashboard")

    st.caption("Customer Purchase Behaviour Analysis")

    st.divider()

    # Customer KPIs

    total_customers = customers["customer_id"].nunique()

    active_customers = (
        customers["total_orders"] > 0
    ).sum()

    repeat_customers = (
        customers["total_orders"] > 1
    ).sum()

    total_customer_revenue = customers["total_spent"].sum()

    repeat_rate = (
        repeat_customers / active_customers * 100
        if active_customers > 0 else 0
    )

    # KPI Cards

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Customers",
        f"{total_customers}"
    )

    col2.metric(
        "Active Customers",
        f"{active_customers}"
    )

    col3.metric(
        "Repeat Customers",
        f"{repeat_customers}"
    )

    col4.metric(
        "Repeat Purchase Rate",
        f"{repeat_rate:.2f}%"
    )

    st.divider()

    # Top 5 Customers

    st.subheader("🏆 Top 5 Customers by Revenue")

    top_customers = customers.sort_values(
        "total_spent",
        ascending=False
    ).head(5)

    customer_chart = px.bar(
        top_customers,
        x="customer_name",
        y="total_spent",
        color="city",
        text_auto=".2s",
        title="Top 5 Customers"
    )

    customer_chart.update_layout(
        template="plotly_white",
        height=400
    )

    st.plotly_chart(
        customer_chart,
        use_container_width=True
    )

    # Repeat vs One-Time Customers

    st.subheader("📊 Customer Purchase Behaviour")

    customer_types = pd.DataFrame({
        "Customer Type": [
            "Repeat Customers",
            "One-Time Customers",
            "No Paid Orders"
        ],
        "Customers": [
            repeat_customers,
            (
                (customers["total_orders"] == 1).sum()
            ),
            (
                (customers["total_orders"] == 0).sum()
            )
        ]
    })

    col1, col2 = st.columns(2)

    with col1:

        fig = px.pie(
            customer_types,
            names="Customer Type",
            values="Customers",
            hole=0.45,
            title="Customer Segmentation"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with col2:

        city_sales = (
            customers.groupby("city", as_index=False)
            .agg(
                revenue=("total_spent", "sum"),
                customers=("customer_id", "nunique")
            )
            .sort_values("revenue", ascending=False)
        )

        fig = px.bar(
            city_sales,
            x="city",
            y="revenue",
            title="Revenue by City",
            text_auto=".2s"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Customer Details

    st.subheader("📋 Customer Details")

    display_customers = customers.sort_values(
        "total_spent",
        ascending=False
    )

    st.dataframe(
        display_customers,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Data source: MySQL | WooCommerce test store | "
        "Synthetic test customer data."
    )
