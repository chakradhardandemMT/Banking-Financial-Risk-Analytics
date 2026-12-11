
import pandas as pd


def calculate_analysis(dataframes):
    customers = dataframes["Customer_Details_Cleaned"].copy()
    loans = dataframes["Loan_Applications_Cleaned"].copy()
    repayments = dataframes["Repayment_History_Cleaned"].copy()
    branches = dataframes["Branch_Details_Cleaned"].copy()

    customers = customers.dropna(subset=["Customer_ID"])

    loans = loans.dropna(subset=["Loan_ID"])
    loans = loans.drop_duplicates(subset=["Loan_ID"], keep="first")

    repayments = repayments.dropna(subset=["Repayment_ID"])

    for column in ["Loan_Amount"]:
        loans[column] = pd.to_numeric(loans[column], errors="coerce").fillna(0)

    for column in ["Amount_Due", "Amount_Paid", "Outstanding_Amount", "Overdue_Days"]:
        repayments[column] = pd.to_numeric(
            repayments[column], errors="coerce"
        )

    repayments["Amount_Due"] = repayments["Amount_Due"].fillna(0)
    repayments["Amount_Paid"] = repayments["Amount_Paid"].fillna(0)
    repayments["Outstanding_Amount"] = repayments["Outstanding_Amount"].fillna(0)
    repayments["Overdue_Days"] = repayments["Overdue_Days"].fillna(0)

    total_customers = customers["Customer_ID"].nunique()
    total_loans = loans["Loan_ID"].nunique()
    total_loan_amount = loans["Loan_Amount"].sum()
    total_repayments_received = repayments["Amount_Paid"].sum()
    total_outstanding_amount = repayments["Outstanding_Amount"].sum()

    overdue_loans = repayments.loc[
        repayments["Overdue_Days"] > 0, "Loan_ID"
    ].nunique()

    high_risk_loans = repayments.loc[
        repayments["Overdue_Days"] > 30, "Loan_ID"
    ].nunique()

    overdue_percentage = (
        overdue_loans / total_loans * 100 if total_loans else 0
    )

    branch_loans = loans.groupby("Branch_ID").agg(
        Loan_Count=("Loan_ID", "nunique"),
        Total_Loan_Amount=("Loan_Amount", "sum")
    ).reset_index()

    loan_branch_mapping = loans[["Loan_ID", "Branch_ID"]]

    repayment_details = repayments.merge(
        loan_branch_mapping,
        on="Loan_ID",
        how="left",
        validate="many_to_one"
    )

    branch_repayments = repayment_details.groupby("Branch_ID").agg(
        Total_Repayments=("Amount_Paid", "sum"),
        Outstanding_Amount=("Outstanding_Amount", "sum")
    ).reset_index()

    branch_overdue = (
        repayment_details[repayment_details["Overdue_Days"] > 0]
        .groupby("Branch_ID")["Loan_ID"]
        .nunique()
        .reset_index(name="Overdue_Loans")
    )

    branch_summary = (
        branches[["Branch_ID", "Branch_Name", "City", "Region"]]
        .merge(branch_loans, on="Branch_ID", how="left")
        .merge(branch_repayments, on="Branch_ID", how="left")
        .merge(branch_overdue, on="Branch_ID", how="left")
    )

    numeric_branch_columns = [
        "Loan_Count",
        "Total_Loan_Amount",
        "Total_Repayments",
        "Outstanding_Amount",
        "Overdue_Loans"
    ]

    branch_summary[numeric_branch_columns] = (
        branch_summary[numeric_branch_columns].fillna(0)
    )

    category_summary = loans.groupby("Loan_Category").agg(
        Loan_Count=("Loan_ID", "nunique"),
        Total_Loan_Amount=("Loan_Amount", "sum")
    ).reset_index()

    repayments["Risk_Category"] = repayments["Overdue_Days"].apply(
        lambda days:
            "Low" if days <= 0
            else "Medium" if days <= 30
            else "High" if days <= 60
            else "Critical"
    )

    risk_distribution = (
        repayments["Risk_Category"]
        .value_counts()
        .rename_axis("Risk_Category")
        .reset_index(name="Repayment_Record_Count")
    )

    kpis = {
        "Total Customers": int(total_customers),
        "Total Loans": int(total_loans),
        "Total Loan Amount": float(total_loan_amount),
        "Total Repayments Received": float(total_repayments_received),
        "Total Outstanding Amount": float(total_outstanding_amount),
        "Overdue Account Count": int(overdue_loans),
        "Overdue Account Percentage": float(overdue_percentage),
        "High Risk Account Count": int(high_risk_loans)
    }

    return {
        "kpis": kpis,
        "branch_summary": branch_summary,
        "category_summary": category_summary,
        "risk_distribution": risk_distribution
    }
