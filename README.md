.

🛒 Retail Sales & Revenue Analytics Dashboard

An interactive Retail Analytics Dashboard built using Streamlit, SQL (SQLite), and Python that enables users to upload retail data and analyze sales performance, revenue trends, customer value, and product insights.

This project demonstrates end-to-end data analytics — from raw CSV ingestion to SQL-based analysis and interactive visualizations.

🚀 Features
📂 Dynamic CSV Upload

Upload Customers, Products, and Sales datasets

No hardcoded data dependency

Automatically builds a relational database

🗄️ SQL-Powered Analytics

Creates a SQLite database from uploaded CSVs

Executes complex SQL joins and aggregations

Demonstrates real-world retail data modeling

📊 Key Business Metrics

Total revenue calculation

Total products sold

Revenue contribution across cities

Top-selling products by units & revenue

🏆 Product Performance Analysis

Best-selling products by quantity

Revenue contribution by product

Interactive bar charts

🌆 City-wise Revenue Insights

Identifies top revenue-generating cities

Supports location-based business decisions

💰 Customer Lifetime Value (LTV)

Calculates customer lifetime value

Ranks customers by total revenue generated

📅 Time-Series Analysis

Daily revenue trend visualization

Helps identify sales patterns and seasonality

🛠️ Tech Stack
Category	Tools
Frontend	Streamlit
Backend	SQLite


📊 Dataset Requirements
Customers CSV
Required columns:
customer_id
customer_name
city

Products CSV
Required columns:
product_id
product_name
price

Sales CSV
Required columns:
sale_id
customer_id
product_id
quantity
sale_date


🧪 Analytics Workflow
Upload retail CSV files

Load data into a SQLite database

Perform SQL joins and aggregations

Compute business KPIs (Revenue, LTV, Product Performance)

Visualize insights using interactive charts

📌 Use Cases
Retail sales performance monitoring

Business revenue analysis

Customer segmentation & value analysis

Data analyst portfolio project

SQL + Python interview demonstration

📸 Screenshots

<img width="1323" height="576" alt="image" src="https://github.com/user-attachments/assets/59869450-5b26-4786-925f-e3a0ae752525" />
<img width="1325" height="575" alt="image" src="https://github.com/user-attachments/assets/729ffa14-7a70-49e7-9fc9-5c6eb5c5ec7d" />
<img width="1316" height="436" alt="image" src="https://github.com/user-attachments/assets/69a32dc0-911e-4eac-9f80-fdc58cd80baf" />


🔮 Future Enhancements

Add filters (date, city, product)

Monthly & yearly revenue trends

Profit margin analysis

Export reports to CSV

Deploy on Streamlit Cloud




Data Processing	Pandas
Visualization	Altair
Language	Python
