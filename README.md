# Shop Orders Data Cleaning & Analytics

## Project Overview

This project demonstrates a data cleaning and analytics workflow using a messy shop orders dataset.

The dataset contains common data quality issues, including duplicate order IDs, inconsistent date formats, missing or invalid amounts, and inconsistent customer names.

The goal is to transform the raw data into a structured and reliable dataset, identify rejected records, generate data quality statistics, and present the results through an interactive dashboard.

## Project Structure

```text
proqu-datacleaning/
├── data/
│   ├── raw_orders.csv
│   ├── clean_orders.csv
│   ├── rejected_orders.csv
│   └── quality_summary.json
├── src/
│   ├── generate_data.py
│   └── clean_data.py
├── dashboard/
│   ├── index.html
│   ├── style.css
│   └── script.js
└── README.md
```

## Data Cleaning Process

### 1. Duplicate Detection
- Uses `order_id` to identify duplicate orders.
- Keeps the first occurrence of each order ID.
- Skips subsequent occurrences and counts them separately.

### 2. Date Validation
Supports the following date formats:
- `YYYY-MM-DD`
- `DD/MM/YYYY`
- `Mon DD, YYYY`

Dates that cannot be parsed are rejected and recorded with a validation reason.

### 3. Amount Validation
- Accepts valid numeric amounts greater than zero.
- Rejects missing, blank, non-numeric, zero, and negative amounts.
- Records the corresponding rejection reason.

### 4. Customer Name Normalization
- Removes unnecessary leading, trailing, and extra spaces.
- Converts customer names to title case.
- Helps standardize customer records for reporting.

### 5. Rejected Records
Invalid orders are stored in `rejected_orders.csv` with their corresponding rejection reasons. When a record contains multiple validation issues, all applicable reasons are recorded.

## Data Quality Results

The tested dataset contains 201 records.

| Metric | Result |
|---|---:|
| Total Records | 201 |
| Accepted Orders | 103 |
| Rejected Orders | 97 |
| Duplicate Orders | 1 |
| Invalid Dates | 25 |
| Invalid Amounts | 84 |

*Note: Invalid date and amount counts may overlap because one order can contain multiple validation issues. Duplicate orders are counted separately.*

## Analytics

The cleaning process also calculates monthly revenue and identifies the five highest-spending customers.

### Monthly Revenue

| Month | Revenue |
|---|---:|
| January 2026 | €2,200 |
| February 2026 | €2,225 |
| March 2026 | €1,950 |
| **Total** | **€6,375** |

### Top 5 Customers

| Customer | Total Spending |
|---|---:|
| Arta Krasniqi | €3,300 |
| Elira Gashi | €1,175 |
| Besnik Hoxha | €625 |
| Gent Shala | €625 |
| Liridona Mustafa | €425 |

## How to Run

### Requirements
- Python 3
- Visual Studio Code (recommended)
- Live Server extension for the dashboard

### Step 1: Generate the Dataset

```bash
python src/generate_data.py
```

This generates the sample raw orders dataset.

### Step 2: Clean and Process the Data

```bash
python src/clean_data.py
```

This processes the raw dataset and generates:
- `clean_orders.csv`
- `rejected_orders.csv`
- `quality_summary.json`

### Step 3: Open the Dashboard

1. Open the project folder in Visual Studio Code.
2. Install the Live Server extension if it is not already installed.
3. Open `dashboard/index.html`.
4. Right-click and select **Open with Live Server**.

The dashboard loads the generated data files and presents the results in an interactive interface.

## Interactive Dashboard

The dashboard provides:

- Overview of accepted orders and unique customers.
- Total revenue and monthly revenue.
- Top five customers by spending.
- Data quality statistics.
- Clean orders table.
- Rejected orders with validation reasons.
- Order search and pagination.

## Technologies Used

- Python
- CSV data processing
- HTML
- CSS
- JavaScript
- JSON
- Git and GitHub

## AI Assistance

AI tools were used during development for guidance, code explanations, debugging, reviewing implementation ideas, and improving the dashboard and documentation.

The generated suggestions were reviewed, tested, and adapted as part of the development process. The project is intended to demonstrate an understanding of the data cleaning workflow and the decisions behind its implementation.

---

**Project:** Shop Orders Data Cleaning & Analytics  
**Repository:** [GitHub – proqu-datacleaning](https://github.com/FFLUTRA/proqu-datacleaning)