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
│   ├── clean_data.py
│   └── cleaning_rules.py
├── tests/
│   └── test_clean_data.py
├── dashboard/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── .gitignore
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

Dates that cannot be parsed, including empty dates, are rejected and recorded with a validation reason.

### 3. Amount Validation

- Accepts valid numeric amounts greater than zero.
- Rejects missing, blank, non-numeric, zero, and negative amounts.
- Rejects non-finite numeric values such as `NaN`, `Infinity`, and `-Infinity`.
- Records the corresponding rejection reason.

### 4. Customer Name Normalization

- Removes unnecessary leading, trailing, and extra spaces.
- Converts customer names to title case.
- Handles empty customer names.
- Helps standardize customer records for reporting.

### 5. Rejected Records

Invalid orders are stored in `rejected_orders.csv` with their corresponding rejection reasons.

When a record contains multiple validation issues, all applicable reasons are recorded.

Duplicate records are handled separately and are not included in the rejected orders file.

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

### Step 1: Clone the Repository

```bash
git clone https://github.com/FFLUTRA/proqu-datacleaning.git
cd proqu-datacleaning
```

### Step 2: Clean and Process the Data

The repository includes a sample raw dataset in `data/raw_orders.csv`.

Run:

```bash
python src/clean_data.py
```

This processes the raw dataset and generates:

- `clean_orders.csv`
- `rejected_orders.csv`
- `quality_summary.json`

### Step 3: Run Automated Tests

Run the following command from the project root directory:

```bash
python -m unittest discover -s tests -v
```

The tests verify:

- Duplicate order detection.
- Valid and invalid amounts.
- Missing amounts.
- Non-finite numeric values (`NaN`, `Infinity`, and `-Infinity`).
- Supported date formats.
- Invalid and empty dates.
- Customer name normalization.
- Empty customer names.

The project includes eight automated tests using Python's built-in `unittest` framework.

### Step 4: Open the Dashboard

1. Open the project folder in Visual Studio Code.
2. Install the Live Server extension if it is not already installed.
3. Open `dashboard/index.html`.
4. Right-click and select **Open with Live Server**.

The dashboard loads the generated data files and presents the results in an interactive interface.

### Optional: Generate a New Sample Dataset

To generate a new sample dataset, run:

```bash
python src/generate_data.py
```

This replaces the existing raw sample dataset with newly generated records. Run the cleaning script again afterward to process it.

Because the sample data is generated with random variations, the results may differ from the reported metrics.

## Interactive Dashboard

The dashboard provides:

- Overview of accepted orders and unique customers.
- Total revenue and monthly revenue.
- Top five customers by spending.
- Data quality statistics.
- Clean orders table.
- Rejected orders with validation reasons.
- Order search and pagination.

## Automated Testing

Automated tests are implemented using Python's built-in `unittest` framework.

The tests directly verify the cleaning functions used by the data processing workflow.

The eight tests cover duplicate detection, amount validation, missing and non-finite amounts, supported and invalid dates, and customer name normalization.

All eight automated tests passed during local verification.

## Decisions, Limitations & Future Improvements

### Key Decisions

- The first occurrence of each `order_id` is kept, while subsequent duplicates are skipped.
- Three date formats are supported to handle inconsistent input data.
- Orders with unreadable dates are rejected rather than assigned an assumed date.
- Amounts must be finite numeric values greater than zero.
- Rejected records retain their original values and include clear rejection reasons.
- Customer names are standardized by removing extra spaces and applying title case.

### Limitations

- Customer name normalization handles differences in spacing and capitalization, but does not automatically correct spelling variations.
- Only the three specified date formats are supported.
- The project uses CSV files rather than a database.
- The sample dataset is relatively small and designed for demonstration purposes.
- The dashboard does not include user authentication or data editing functionality.

### Future Improvements

With more time, I would:

- Implement fuzzy matching to identify possible customer name spelling variations.
- Add support for more date formats and input validation edge cases.
- Introduce database storage for larger datasets.
- Expand automated tests to cover more data quality scenarios.
- Add automated testing for the dashboard.
- Improve scalability and performance for larger datasets.

## Technologies Used

- Python
- CSV data processing
- HTML
- CSS
- JavaScript
- JSON
- Git and GitHub
- Python unittest

## AI Assistance

AI tools were used during development for guidance, code explanations, debugging, reviewing implementation ideas, and improving the dashboard and documentation.

The generated suggestions were reviewed, tested, and adapted as part of the development process.

The project is intended to demonstrate an understanding of the data cleaning workflow and the decisions behind its implementation.

---

**Project:** Shop Orders Data Cleaning & Analytics

**Repository:** [GitHub – proqu-datacleaning](https://github.com/FFLUTRA/proqu-datacleaning)