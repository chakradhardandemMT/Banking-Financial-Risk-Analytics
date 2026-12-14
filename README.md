# Banking & Financial Risk Analytics

## Project Overview

The Banking & Financial Risk Analytics project is an end-to-end data analytics and AI-powered financial reporting solution designed to analyze banking operations, monitor loan performance, identify repayment risks, and generate management reports.

The project is divided into two parts:

- **Part A:** Banking Financial Risk Analytics using Python, Excel, and Power BI.
- **Part B:** AI-Powered Financial Analysis and Report Generator using Python, Streamlit, and Llama 3.2.

The project uses synthetically generated banking data to demonstrate financial analytics, risk monitoring, data visualization, and AI-assisted reporting.

---

# Part A – Banking Financial Risk Analytics

## Objective

To analyze banking financial data, understand loan portfolio performance, monitor repayments, identify overdue loans, and evaluate financial risks through interactive dashboards.

## Technologies Used

- Python
- Pandas
- Faker
- Random
- Excel
- Power BI
- DAX

## Dataset Generation

Python is used to generate fictional banking datasets with the help of Faker, Random, and Pandas.

The project contains four main datasets:

| Dataset | Records |
|---|---:|
| Branches | 20 |
| Customers | 501 raw records |
| Loans | 700 |
| Repayments | 3,000 |

## Data Cleaning and Excel Analysis

The generated raw data is imported into Excel for data cleaning and preparation.

Activities include:

- Identifying duplicate records.
- Handling missing values.
- Correcting inconsistent data.
- Identifying invalid records.
- Creating calculated columns.
- Documenting data quality issues and cleaning methods.
- Maintaining separate raw and cleaned datasets.

## Power BI Dashboards

Three interactive dashboard pages are developed:

### 1. Executive Financial Overview
- Total customers.
- Total loans.
- Total loan amount.
- Total outstanding amount.
- Total repayments received.
- Key financial performance indicators.

### 2. Loan Portfolio Analysis
- Loan distribution by category.
- Loan amount analysis.
- Loan status analysis.
- Branch-wise loan performance.

### 3. Repayment and Risk Analysis
- Repayment performance.
- Overdue loan analysis.
- High-risk loan identification.
- Risk distribution.
- Repayment status analysis.

## Key Financial Results

| Metric | Result |
|---|---:|
| Total Customers | 500 |
| Total Loans | 700 |
| Total Loan Amount | ₹939,863,584 |
| Total Outstanding Amount | ₹28,575,873.31 |
| Total Repayments Received | ₹47,375,005.51 |
| Overdue Loans | 566 |
| Overdue Percentage | 80.86% |
| High-Risk Loans | 435 |

---

# Part B – AI-Powered Financial Analysis & Report Generator

## Objective

To develop an AI-powered application that accepts cleaned banking Excel data, calculates financial KPIs, generates executive summaries, answers financial questions, provides insights, and creates downloadable Word reports.

## Technologies Used

- Python
- Pandas
- Streamlit
- Ollama
- Llama 3.2 (3B)
- OpenPyXL
- Python-docx
- Matplotlib

## Application Architecture

The application is developed using a modular Python architecture.

| File | Responsibility |
|---|---|
| `app.py` | Streamlit user interface and application workflow |
| `validation.py` | Excel workbook and column validation |
| `analysis.py` | Financial KPI calculations and data analysis |
| `ai_report.py` | AI executive summaries, question answering, and insights |
| `report_builder.py` | Word report generation |
| `requirements.txt` | Python dependencies |

## Application Features

### 1. Excel Workbook Upload
- Upload the cleaned banking Excel workbook.
- Validate required worksheets.
- Check required columns.
- Display validation errors and warnings.

### 2. Financial Analysis
Python and Pandas calculate financial KPIs, including:

- Total customers.
- Total loans.
- Total loan amount.
- Total repayments received.
- Total outstanding amount.
- Overdue loan count.
- Overdue percentage.
- High-risk loan count.

### 3. Interactive Financial Dashboard

The Streamlit dashboard displays financial KPIs, branch performance, loan category analysis, risk distribution, and loan amount visualizations.

### 4. AI Financial Assistant

Llama 3.2 is integrated locally through Ollama.

Users can:
- Generate executive summaries.
- Ask natural-language questions about banking data.
- Receive explanations based on calculated financial information.

### 5. AI Insights and Recommendations

The application generates financial insights and practical recommendations to help management understand repayment performance and potential risk areas.

### 6. Word Report Generation

The application generates a downloadable Word report containing:

- Executive summary.
- Financial KPIs.
- Branch performance.
- Loan category analysis.
- Risk distribution.
- AI-generated insights.
- Financial analysis disclaimer.

## AI Integration

The application uses a local Llama 3.2 model through Ollama.

The workflow is:

1. Python calculates financial figures.
2. Aggregated financial information is prepared.
3. The information is sent to the local Llama model.
4. Llama generates explanations and recommendations.
5. Python-docx creates the downloadable Word report.

Python remains the source of truth for financial calculations. The AI is used to explain the results, not to independently calculate or invent financial figures.

---

# Installation and Execution

## Prerequisites

- Python 3.12
- Git
- Microsoft Excel or a compatible spreadsheet application
- Power BI Desktop
- Ollama (required for Part B AI features)

## Part A – Running the Python Data Generator

Navigate to the Python folder:

```bash
cd Python
```

Run:

```bash
python generate_banking_data.py
```

The generated banking datasets are exported into an Excel workbook.

Open the workbook in Excel to perform data cleaning and analysis.

Use Power BI Desktop to build and explore the financial dashboards.

## Part B – Running the AI Application

Navigate to the Part 2 folder:

```bash
cd Part_2_AI_Report_Generator
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install and start Ollama separately, then download the required model:

```bash
ollama pull llama3.2:3b
```

Run the Streamlit application:

```bash
streamlit run app.py
```

Open the local application in your browser:

```text
http://localhost:8501
```

Upload the cleaned banking Excel workbook and explore the application features.

---

# Project Structure

```text
Banking-Financial-Risk-Analytics/
│
├── Python/
│   └── generate_banking_data.py
│
├── Excel/
│   ├── Banking_Risk_Analysis_Raw.xlsx
│   └── Banking_Risk_Analysis_Excel_Cleaned.xlsx
│
├── PowerBI/
│   └── Power BI dashboard files
│
├── Documentation/
│   └── Project documentation
│
├── Part_2_AI_Report_Generator/
│   ├── app.py
│   ├── validation.py
│   ├── analysis.py
│   ├── ai_report.py
│   ├── report_builder.py
│   ├── requirements.txt
│   ├── workbook_details.txt
│   ├── wordfiles/
│   ├── sample_reports/
│   ├── screenshots/
│   └── .gitignore
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

# Business Value

This project demonstrates how banking data can be transformed into meaningful financial insights.

It helps demonstrate:

- Better visibility into loan portfolio performance.
- Identification of overdue and high-risk accounts.
- Branch-wise financial performance monitoring.
- Improved understanding of repayment trends.
- Faster preparation of management reports.
- AI-assisted financial explanations and recommendations.

# Important Disclaimer

This project uses fictional, synthetically generated banking data for educational and demonstration purposes.

The AI-generated insights are intended to support financial analysis and human review. They are not financial advice, credit decisions, or automated loan approval recommendations.

---

# Future Enhancements

- Add more advanced data validation and cleaning.
- Introduce additional financial risk indicators.
- Generate PDF reports.
- Add interactive financial charts.
- Improve AI question-answering capabilities.
- Add historical trend analysis.
- Introduce automated report scheduling.

---

**Project:** Banking & Financial Risk Analytics  
**Part A:** Python, Excel, and Power BI  
**Part B:** Python, Streamlit, Ollama, and Llama 3.2
