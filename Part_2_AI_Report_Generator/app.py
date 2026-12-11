
import streamlit as st
import pandas as pd
from pathlib import Path

from validation import validate_workbook
from analysis import calculate_analysis
from ai_report import (
    generate_executive_summary,
    answer_data_question,
    generate_insights
)
from report_builder import generate_word_report


st.set_page_config(
    page_title="Banking Financial Risk Analytics",
    page_icon="🏦",
    layout="wide"
)

if "loaded_file_name" not in st.session_state:
    st.session_state.loaded_file_name = None

if "analysis_results" not in st.session_state:
    st.session_state.analysis_results = None

if "executive_summary" not in st.session_state:
    st.session_state.executive_summary = ""

if "insights" not in st.session_state:
    st.session_state.insights = ""

if "answer" not in st.session_state:
    st.session_state.answer = ""

st.title("🏦 Banking & Financial Risk Analytics")
st.write("AI-Powered Financial Analysis and Report Generator")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a Page",
    [
        "Dashboard",
        "AI Financial Assistant",
        "AI Insights",
        "Download Report"
    ]
)

st.sidebar.subheader("Upload Excel Workbook")

uploaded_file = st.sidebar.file_uploader(
    "Upload your cleaned banking Excel file",
    type=["xlsx"]
)

if uploaded_file is not None:
    if st.session_state.loaded_file_name != uploaded_file.name:
        uploaded_file.seek(0)

        with st.spinner("Validating Excel workbook..."):
            dataframes, errors, warnings = validate_workbook(uploaded_file)

        st.session_state.loaded_file_name = uploaded_file.name
        st.session_state.analysis_results = None
        st.session_state.executive_summary = ""
        st.session_state.insights = ""
        st.session_state.answer = ""

        st.session_state.validation_errors = errors
        st.session_state.validation_warnings = warnings

        if not errors:
            with st.spinner("Analyzing financial data..."):
                st.session_state.analysis_results = calculate_analysis(dataframes)
                st.session_state.dataframes = dataframes

    if st.session_state.get("validation_errors"):
        st.error("Excel validation failed.")

        for error in st.session_state.validation_errors:
            st.write(f"- {error}")

    elif st.session_state.analysis_results is not None:
        st.success("Excel workbook validated and analyzed successfully.")

        for warning in st.session_state.get("validation_warnings", []):
            st.warning(warning)

else:
    st.info("Upload your cleaned Excel workbook from the sidebar to begin.")

analysis_results = st.session_state.analysis_results


if analysis_results is not None:

    if page == "Dashboard":

        st.header("Financial Dashboard")

        kpis = analysis_results["kpis"]

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Customers", f'{kpis["Total Customers"]:,}')
        col2.metric("Total Loans", f'{kpis["Total Loans"]:,}')
        col3.metric("Total Loan Amount", f'₹{kpis["Total Loan Amount"]:,.0f}')
        col4.metric("Average Overdue", f'{kpis["Overdue Account Percentage"]:.2f}%')

        col5, col6, col7, col8 = st.columns(4)

        col5.metric("Repayments Received", f'₹{kpis["Total Repayments Received"]:,.0f}')
        col6.metric("Outstanding Amount", f'₹{kpis["Total Outstanding Amount"]:,.0f}')
        col7.metric("Overdue Loans", f'{kpis["Overdue Account Count"]:,}')
        col8.metric("High Risk Loans", f'{kpis["High Risk Account Count"]:,}')

        st.subheader("Branch Performance")
        st.dataframe(
            analysis_results["branch_summary"],
            use_container_width=True
        )

        st.subheader("Loan Category Analysis")
        st.dataframe(
            analysis_results["category_summary"],
            use_container_width=True
        )

        st.subheader("Risk Distribution")
        st.dataframe(
            analysis_results["risk_distribution"],
            use_container_width=True
        )

        st.subheader("Loan Amount by Branch")

        branch_chart = analysis_results["branch_summary"].set_index(
            "Branch_Name"
        )[["Total_Loan_Amount"]]

        st.bar_chart(branch_chart)

    elif page == "AI Financial Assistant":

        st.header("AI Financial Assistant")

        st.subheader("Executive Summary")

        if st.button("Generate Executive Summary"):
            with st.spinner("Llama is generating the executive summary..."):
                st.session_state.executive_summary = (
                    generate_executive_summary(analysis_results)
                )

        if st.session_state.executive_summary:
            st.write(st.session_state.executive_summary)

        st.divider()

        st.subheader("Ask Questions About Your Banking Data")

        question = st.text_area(
            "Enter your financial question",
            placeholder="Example: Which financial indicators show repayment risk?"
        )

        if st.button("Ask AI"):
            if question.strip():
                with st.spinner("Llama is analyzing your question..."):
                    st.session_state.answer = answer_data_question(
                        question,
                        analysis_results
                    )
            else:
                st.warning("Please enter a question.")

        if st.session_state.answer:
            st.subheader("AI Answer")
            st.write(st.session_state.answer)

    elif page == "AI Insights":

        st.header("AI Insights and Recommendations")

        if st.button("Generate Five AI Insights"):
            with st.spinner("Llama is generating financial insights..."):
                st.session_state.insights = generate_insights(
                    analysis_results
                )

        if st.session_state.insights:
            st.write(st.session_state.insights)

    elif page == "Download Report":

        st.header("Download Financial Analysis Report")

        st.write(
            "Generate a Word report containing financial KPIs, "
            "branch performance, loan category analysis, risk distribution "
            "and AI-generated explanations."
        )

        if st.button("Generate Word Report"):

            if not st.session_state.executive_summary:
                with st.spinner("Generating executive summary..."):
                    st.session_state.executive_summary = (
                        generate_executive_summary(analysis_results)
                    )

            if not st.session_state.insights:
                with st.spinner("Generating AI insights..."):
                    st.session_state.insights = generate_insights(
                        analysis_results
                    )

            with st.spinner("Creating Word report..."):
                report_path = generate_word_report(
                    analysis_results,
                    st.session_state.executive_summary,
                    st.session_state.insights,
                    "Banking_Financial_Risk_Report.docx"
                )

            with open(report_path, "rb") as report_file:
                report_bytes = report_file.read()

            st.success("Word report generated successfully.")

            st.download_button(
                label="Download Word Report",
                data=report_bytes,
                file_name="Banking_Financial_Risk_Report.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
            )

else:
    if uploaded_file is not None and page != "Dashboard":
        st.warning("Please correct the Excel validation errors before proceeding.")
