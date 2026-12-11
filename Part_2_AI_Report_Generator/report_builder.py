
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from datetime import datetime


def add_heading(document, text, level=1):
    document.add_heading(text, level=level)


def add_kpi_table(document, kpis):
    table = document.add_table(rows=1, cols=2)
    table.style = "Table Grid"

    table.rows[0].cells[0].text = "Financial KPI"
    table.rows[0].cells[1].text = "Value"

    for name, value in kpis.items():
        cells = table.add_row().cells
        cells[0].text = name

        if isinstance(value, float):
            if "Percentage" in name:
                cells[1].text = f"{value:.2f}%"
            else:
                cells[1].text = f"₹{value:,.2f}"
        else:
            cells[1].text = str(value)


def add_dataframe_table(document, dataframe):
    table = document.add_table(rows=1, cols=len(dataframe.columns))
    table.style = "Table Grid"

    for index, column in enumerate(dataframe.columns):
        table.rows[0].cells[index].text = str(column)

    for _, row in dataframe.iterrows():
        cells = table.add_row().cells

        for index, value in enumerate(row):
            if isinstance(value, float):
                cells[index].text = f"{value:,.2f}"
            else:
                cells[index].text = str(value)


def generate_word_report(
    analysis_results,
    executive_summary,
    insights,
    output_path="Banking_Financial_Risk_Report.docx"
):
    document = Document()

    section = document.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)

    styles = document.styles
    styles["Normal"].font.name = "Arial"
    styles["Normal"].font.size = Pt(10)

    title = document.add_heading(
        "BANKING & FINANCIAL RISK ANALYSIS REPORT",
        0
    )
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    date_paragraph = document.add_paragraph(
        f"Report Generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )
    date_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    add_heading(document, "1. Executive Summary")
    document.add_paragraph(executive_summary)

    add_heading(document, "2. Financial KPI Overview")
    add_kpi_table(document, analysis_results["kpis"])

    add_heading(document, "3. Branch Performance")
    add_dataframe_table(
        document,
        analysis_results["branch_summary"]
    )

    add_heading(document, "4. Loan Category Analysis")
    add_dataframe_table(
        document,
        analysis_results["category_summary"]
    )

    add_heading(document, "5. Risk Distribution")
    add_dataframe_table(
        document,
        analysis_results["risk_distribution"]
    )

    add_heading(document, "6. AI Insights and Recommendations")
    document.add_paragraph(insights)

    add_heading(document, "7. Important Disclaimer")
    document.add_paragraph(
        "This report is generated using synthetic banking data for "
        "educational and analytical purposes. AI-generated observations "
        "and recommendations are intended to support human review. "
        "They must not be treated as automatic loan approval or rejection "
        "decisions."
    )

    document.save(output_path)

    return output_path
