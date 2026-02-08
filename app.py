import streamlit as st
import pandas as pd
import sqlite3
import altair as alt

# ----------------------------------------
# STREAMLIT APP
# ----------------------------------------

st.set_page_config(page_title="Retail Sales & Revenue Analytics", layout="wide")
st.title("🛒 Retail Sales & Revenue Analytics Dashboard")
st.write("Upload your CSVs to analyze sales, customers, and product performance.")

# ----------------------------------------
# FILE UPLOAD SECTION
# ----------------------------------------

customers_file = st.file_uploader("Upload Customers CSV", type=["csv"])
products_file = st.file_uploader("Upload Products CSV", type=["csv"])
sales_file = st.file_uploader("Upload Sales CSV", type=["csv"])

if customers_file and products_file and sales_file:
    customers = pd.read_csv(customers_file)
    products = pd.read_csv(products_file)
    sales = pd.read_csv(sales_file)

    st.success("CSV files uploaded successfully!")

    # ----------------------------------------
    # CREATE SQLITE DATABASE
    # ----------------------------------------
    
    conn = sqlite3.connect("retail_sales.db")

    customers.to_sql("customers", conn, if_exists="replace", index=False)
    products.to_sql("products", conn, if_exists="replace", index=False)
    sales.to_sql("sales", conn, if_exists="replace", index=False)

    st.success("Database created and tables loaded!")

    # ----------------------------------------
    # SQL QUERIES
    # ----------------------------------------

    def query_db(sql):
        return pd.read_sql_query(sql, conn)

    # Total Revenue
    revenue_df = query_db("""
    SELECT SUM(s.quantity * p.price) AS total_revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id;
    """)

    # Top Products
    top_products = query_db("""
    SELECT p.product_name, 
           SUM(s.quantity) AS units_sold,
           SUM(s.quantity * p.price) AS revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.product_id
    ORDER BY revenue DESC;
    """)

    # City-wise Revenue
    city_revenue = query_db("""
    SELECT c.city, 
           SUM(s.quantity * p.price) AS revenue
    FROM sales s
    JOIN customers c ON s.customer_id = c.customer_id
    JOIN products p ON s.product_id = p.product_id
    GROUP BY c.city
    ORDER BY revenue DESC;
    """)

    # LTV
    customer_ltv = query_db("""
    SELECT c.customer_name,
           SUM(s.quantity * p.price) AS lifetime_value
    FROM sales s
    JOIN customers c ON s.customer_id = c.customer_id
    JOIN products p ON s.product_id = p.product_id
    GROUP BY c.customer_id
    ORDER BY lifetime_value DESC;
    """)

    # Daily Revenue
    daily_revenue = query_db("""
    SELECT sale_date,
           SUM(quantity * price) AS revenue
    FROM sales
    JOIN products USING(product_id)
    GROUP BY sale_date
    ORDER BY sale_date;
    """)

    # ----------------------------------------
    # DASHBOARD
    # ----------------------------------------

    st.header("📊 Key Metrics")

    col1, col2 = st.columns(2)
    col1.metric("Total Revenue", f"₹{int(revenue_df['total_revenue'][0]):,}")
    col2.metric("Total Products Sold", int(top_products["units_sold"].sum()))

    # ----------------------------------------
    # TOP PRODUCTS SECTION
    # ----------------------------------------
    
    st.header("🏆 Top Selling Products")
    st.dataframe(top_products)

    chart_products = alt.Chart(top_products).mark_bar().encode(
        x="product_name",
        y="revenue",
        tooltip=["product_name", "units_sold", "revenue"]
    )
    st.altair_chart(chart_products, use_container_width=True)

    # ----------------------------------------
    # CITY REVENUE
    # ----------------------------------------
    st.header("🌆 Revenue by City")
    st.dataframe(city_revenue)

    chart_city = alt.Chart(city_revenue).mark_bar().encode(
        x="city",
        y="revenue",
        tooltip=["city", "revenue"]
    )
    st.altair_chart(chart_city, use_container_width=True)

    # ----------------------------------------
    # CUSTOMER LTV
    # ----------------------------------------
    st.header("💰 Customer Lifetime Value")
    st.dataframe(customer_ltv)

    chart_ltv = alt.Chart(customer_ltv).mark_bar().encode(
        x="customer_name",
        y="lifetime_value",
        tooltip=["customer_name", "lifetime_value"]
    )
    st.altair_chart(chart_ltv, use_container_width=True)

    # ----------------------------------------
    # DAILY REVENUE
    # ----------------------------------------
    st.header("📅 Daily Revenue Trend")
    st.line_chart(daily_revenue.set_index("sale_date"))

    conn.close()
else:
    st.warning("Please upload all 3 CSV files to continue.")
