
# E-Commerce Business Intelligence Dashboard

## Project Overview

This project is an end-to-end E-Commerce Business Intelligence solution developed to analyse online store sales, product performance, and customer purchasing behaviour.

The project uses the WooCommerce REST API to extract e-commerce data, Python for data extraction and transformation, MySQL for data storage and SQL analysis, and Streamlit with Plotly to build an interactive business dashboard.

The dashboard helps understand sales trends, identify top-performing products and categories, and analyse customer retention.

### Business Objectives

- Monitor overall sales performance.
- Identify the highest-revenue months.
- Analyse product and category performance.
- Understand customer purchasing behaviour.
- Measure repeat purchase rates.
- Generate actionable business recommendations.


---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data extraction, transformation and validation |
| WooCommerce REST API | E-commerce data source |
| MySQL | Data storage and SQL analysis |
| Pandas | Data cleaning and transformation |
| SQLAlchemy | Python–MySQL connection |
| Streamlit | Interactive dashboard development |
| Plotly | Interactive charts and visualizations |
| Git & GitHub | Version control and project hosting |

## Project Architecture

The project follows an ETL (Extract, Transform, Load) pipeline.

```text
WooCommerce REST API
        |
        v
Python Data Extraction
        |
        v
Data Transformation
        |
        v
Data Validation
        |
        v
MySQL Database
        |
        v
SQL Reporting Views
        |
        v
Python + Streamlit
        |
        v
Interactive BI Dashboard
```

### ETL Process

1. **Extract:** Retrieve products, customers and orders from WooCommerce REST API.
2. **Transform:** Clean and organize the extracted data using Python and Pandas.
3. **Validate:** Check missing values, duplicate records and data consistency.
4. **Load:** Store the processed data in MySQL tables.
5. **Analyse:** Create SQL views to calculate business metrics.
6. **Visualize:** Present insights through an interactive Streamlit dashboard.


---

## Database Design

The project uses MySQL to store structured e-commerce data.

### Database Tables

| Table | Description |
|---|---|
| products | Product details, prices and categories |
| customers | Customer information and locations |
| orders | Order details, status and dates |
| order_items | Individual products and quantities within orders |

### SQL Reporting Views

| View | Purpose |
|---|---|
| vw_paid_order_details | Detailed product-level sales analysis |
| vw_monthly_sales | Monthly revenue and order analysis |
| vw_product_performance | Product revenue and units sold |
| vw_customer_analytics | Customer spending and purchase behaviour |

## Dashboard Features

The interactive dashboard contains three main sections.

### 1. Executive Overview

- Total paid-status revenue
- Number of paid-status orders
- Average Order Value (AOV)
- Units sold
- Monthly revenue trends
- Category revenue analysis
- Key business insights
- Business recommendations

### 2. Product Performance

- Top-performing products
- Product revenue analysis
- Category-wise revenue
- Units sold by product
- Product performance details

### 3. Customer Analytics

- Total customers
- Active customers
- Repeat customers
- Repeat purchase rate
- Top customers by revenue
- Customer segmentation
- Revenue by city

The dashboard also includes a date-range filter to analyse selected periods.


---

## Key Business Insights

The analysis identified the following business findings from the test dataset.

| Metric | Result |
|---|---:|
| Total Paid-Status Revenue | ₹1,43,608 |
| Paid-Status Orders | 23 |
| Average Order Value | ₹6,243.83 |
| Units Sold | 92 |
| Total Customers | 20 |
| Active Paying Customers | 11 |
| Repeat Customers | 7 |
| Repeat Purchase Rate | 63.64% |

### Business Findings

**1. Best Revenue Month**

November 2026 generated the highest paid-status revenue of ₹38,479.

**2. Best Performing Category**

Electronics generated the highest category revenue of ₹51,479.

**3. Top Performing Product**

Smart Fitness Watch generated the highest product revenue of ₹27,992.

**4. Customer Retention**

7 out of 11 active paying customers made more than one purchase, resulting in a repeat purchase rate of 63.64%.

### Business Recommendations

- Maintain sufficient inventory for high-performing Electronics products.
- Explore promotional campaigns and product bundles for top-selling products.
- Encourage one-time customers to make repeat purchases through loyalty offers.
- Analyse November's product and category mix to identify opportunities for future campaigns.


---

## Installation and Execution

### Prerequisites

- Python 3.10+
- MySQL 8.0+
- WooCommerce store with REST API access

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Ecommerce_BI
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install pandas sqlalchemy pymysql requests python-dotenv requests-oauthlib streamlit plotly
```

### 4. Configure Environment Variables

Create a `.env` file with your own WooCommerce API and MySQL credentials.

Required variables:

```text
WC_STORE_URL=
WC_CONSUMER_KEY=
WC_CONSUMER_SECRET=
DB_HOST=
DB_USER=
DB_PASSWORD=
DB_NAME=
```

Never upload `.env` or API credentials to GitHub.

### 5. Run the Dashboard

```bash
streamlit run app.py
```

Open the local Streamlit URL displayed in your terminal.

## Project Limitations and Future Improvements

### Current Limitations

- The project uses synthetic WooCommerce test data.
- Historical order dates are simulated for portfolio analysis.
- Revenue is calculated from completed and processing order statuses; actual payment settlements are not verified.
- The dataset is relatively small and is intended for demonstration.

### Future Improvements

- Automate scheduled API data extraction.
- Implement incremental data loading.
- Add inventory and stock analysis.
- Develop sales forecasting.
- Integrate additional business performance metrics.
