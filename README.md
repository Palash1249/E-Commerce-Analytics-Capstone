# 🛒 E-Commerce Analytics Capstone

An end-to-end **E-Commerce Data Analytics** project developed as a capstone project. The solution combines **Python, Pandas, SQL, and Streamlit** to clean, analyze, visualize, and communicate business performance insights from e-commerce sales data.

## 🔗 Live Dashboard

> **Coming soon:** The Streamlit dashboard will be deployed after the GitHub repository is connected to Streamlit Community Cloud.

---

## 📌 Project Overview

The objective of this project is to build a production-style analytics solution that helps business stakeholders understand:

- Sales performance
- Profitability
- Product performance
- Customer behavior
- Regional performance
- Payment preferences
- Monthly sales and profit trends

The project follows a complete analytics workflow:

```text
Raw Dataset
     ↓
Data Cleaning & Transformation
     ↓
Exploratory Data Analysis
     ↓
SQL Business Analysis
     ↓
Interactive Streamlit Dashboard
     ↓
Business Insights
     ↓
Executive Reporting
```

---

## 🎯 Business Objectives

The dashboard is designed to answer questions such as:

1. What are the total sales and profit?
2. How many orders and customers does the business have?
3. Which categories generate the most revenue?
4. Which regions contribute the most sales?
5. Which products are the top and bottom performers?
6. Which categories generate the highest profit?
7. How do sales and profit change over time?
8. Which customers contribute the most revenue?
9. How frequently do customers place orders?
10. Which payment methods are most commonly used?

---

## 📊 Dashboard Features

### 1. Executive Overview

The Executive Overview provides a high-level view of business performance.

**KPIs:**
- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Average Order Value

**Visualizations:**
- Monthly Sales & Profit Trend
- Sales by Category
- Sales by Region
- Business Snapshot

---

### 2. Product & Sales Analysis

This page focuses on product-level and category-level performance.

**KPIs:**
- Total Sales
- Total Profit
- Total Quantity
- Profit Margin

**Analysis:**
- Top 10 Products by Sales
- Bottom 10 Products by Sales
- Profit by Category
- Monthly Sales & Profit
- Sub-Category Performance

---

### 3. Customer Analytics

This page focuses on customer value and purchasing behavior.

**KPIs:**
- Total Customers
- Sales per Customer
- Orders per Customer
- Average Order Value

**Analysis:**
- Top 10 Customers by Sales
- Customer Revenue vs Orders
- Customers by Region
- Orders by Payment Method
- Top Customer Details

---

## 🔎 Interactive Filters

The dashboard provides interactive filters for:

- Year
- Category
- Region
- Payment Mode

Changing a filter dynamically updates the dashboard analysis.

---

## 🧹 Data Cleaning & Transformation

The dataset was prepared before dashboard development.

The preprocessing workflow includes:

- Loading the raw e-commerce dataset
- Checking data types
- Handling date fields
- Converting order dates to proper datetime format
- Creating year and month-level time fields
- Preparing numerical fields for analysis
- Checking missing values
- Creating analysis-ready sales and profit metrics

The cleaned dataset is stored in:

```text
data/processed/ecommerce_cleaned.csv
```

---

## 🗄️ SQL Analysis

SQL was used to perform business-oriented analysis on the e-commerce dataset.

The SQL script is available at:

```text
sql/ecommerce_analysis.sql
```

The analysis covers areas such as:

- Total sales
- Total profit
- Order analysis
- Customer analysis
- Category performance
- Regional performance
- Product performance
- Monthly trends

---

## 🐍 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and application development |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical calculations |
| Plotly | Interactive data visualization |
| Streamlit | Interactive web dashboard |
| SQL | Business data analysis |
| Jupyter Notebook | Data exploration and documentation |
| Git & GitHub | Version control and project hosting |

---

## 📁 Project Structure

```text
E-Commerce-Analytics-Capstone/
│
├── data/
│   ├── raw/
│   │   └── Ecommerce_Sales_Data_2024_2025.csv
│   │
│   └── processed/
│       └── ecommerce_cleaned.csv
│
├── notebooks/
│   └── Ecommerce_Analytics_Capstone_Notebook.ipynb
│
├── sql/
│   └── ecommerce_analysis.sql
│
├── app.py
├── requirements.txt
├── README.md
│
├── screenshots/
│   ├── executive_overview.png
│   ├── product_sales.png
│   └── customer_analytics.png
│
├── report/
│   └── E-Commerce_Analytics_Project_Report.pdf
│
└── demo/
    └── demo_script.md
```

> Some folders, including `report`, `screenshots`, and `demo`, are added during the final documentation and submission stages.

---

## 🚀 Run the Dashboard Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd E-Commerce-Analytics-Capstone
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start Streamlit

```bash
streamlit run app.py
```

The dashboard will open locally at:

```text
http://localhost:8501
```

---

## 📦 Requirements

The main Python packages used by the project are:

```text
streamlit
pandas
numpy
plotly
```

All dependencies are listed in:

```text
requirements.txt
```

---

## 💡 Key Business Insights

The dashboard enables management to identify:

- Overall revenue and profitability performance
- Highest-performing product categories
- Strongest sales regions
- Best-selling products
- Underperforming products
- Category-level profitability
- Customer revenue concentration
- Payment method preferences
- Monthly changes in sales and profit

The final project report will provide a detailed interpretation of these findings and their potential business implications.

---

## 📈 Business Value

This solution transforms raw transactional data into an interactive business intelligence tool.

It can help decision-makers:

- Monitor business KPIs
- Identify high-performing products
- Detect weak product performance
- Understand regional sales patterns
- Evaluate profitability
- Understand customer contribution
- Support data-driven business decisions

---

## 🎥 Project Demo

A 3–5 minute demonstration video will be added as part of the final capstone submission.

The demo will cover:

1. Project objective
2. Dataset and preprocessing
3. SQL analysis
4. Dashboard functionality
5. Business insights
6. Final conclusion

---

## 👨‍💻 Author

**Palash Halder**

Computer Science & Engineering

---

## 📄 Project Status

**Status:** Completed — Dashboard built and ready for deployment.

### Upcoming finalization steps

- [ ] Push final project to GitHub
- [ ] Deploy Streamlit dashboard
- [ ] Add live dashboard URL
- [ ] Add dashboard screenshots
- [ ] Create project report PDF
- [ ] Create demo video
- [ ] Final repository cleanup
