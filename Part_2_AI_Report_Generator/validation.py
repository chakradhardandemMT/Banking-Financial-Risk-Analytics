
import pandas as pd

REQUIRED_SHEETS = {
    "Customer_Details_Cleaned": [
        "Customer_ID",
        "Customer_Name",
        "Age",
        "Employment_Type",
        "Monthly_Income",
        "City",
        "Branch_ID"
    ],
    "Loan_Applications_Cleaned": [
        "Loan_ID",
        "Customer_ID",
        "Loan_Type",
        "Loan_Amount",
        "Interest_Rate",
        "Loan_Tenure_Months",
        "EMI_Amount",
        "Application_Date",
        "Loan_Status",
        "Branch_ID",
        "Loan_Category"
    ],
    "Repayment_History_Cleaned": [
        "Repayment_ID",
        "Loan_ID",
        "Due_Date",
        "Payment_Date",
        "Amount_Due",
        "Amount_Paid",
        "Payment_Status",
        "Outstanding_Amount",
        "Overdue_Days"
    ],
    "Branch_Details_Cleaned": [
        "Branch_ID",
        "Branch_Name",
        "City",
        "Region"
    ]
}


def validate_workbook(uploaded_file):
    dataframes = {}
    errors = []
    warnings = []

    try:
        excel_file = pd.ExcelFile(uploaded_file)
    except Exception as e:
        return {}, [f"Unable to read Excel workbook: {e}"], []

    for sheet_name, required_columns in REQUIRED_SHEETS.items():
        if sheet_name not in excel_file.sheet_names:
            errors.append(f"Missing sheet: {sheet_name}")
            continue

        try:
            df = pd.read_excel(excel_file, sheet_name=sheet_name)
            df = df.dropna(axis=1, how="all")

            if df.empty:
                errors.append(f"{sheet_name} is empty.")
                continue

            missing_columns = [
                column for column in required_columns
                if column not in df.columns
            ]

            if missing_columns:
                errors.append(
                    f"{sheet_name} is missing columns: {missing_columns}"
                )
                continue

            dataframes[sheet_name] = df[required_columns].copy()

        except Exception as e:
            errors.append(f"Error reading {sheet_name}: {e}")

    if not errors:
        loan_df = dataframes["Loan_Applications_Cleaned"]

        valid_loan_ids = loan_df.loc[
            loan_df["Loan_ID"].notna(), "Loan_ID"
        ]

        duplicate_count = valid_loan_ids.duplicated().sum()

        if duplicate_count > 0:
            warnings.append(
                f"Found {duplicate_count} duplicate valid Loan_ID records."
            )

    return dataframes, errors, warnings
