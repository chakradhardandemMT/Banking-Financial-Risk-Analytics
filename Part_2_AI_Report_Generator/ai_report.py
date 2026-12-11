
import json
import ollama

MODEL_NAME = "llama3.2:3b"


def prepare_business_context(analysis_results):
    kpis = analysis_results["kpis"]

    context = {
        "currency": "INR (Indian Rupees)",
        "financial_kpis": {
            "Total Customers": kpis["Total Customers"],
            "Total Loans": kpis["Total Loans"],
            "Total Loan Amount": round(kpis["Total Loan Amount"], 2),
            "Total Repayments Received": round(
                kpis["Total Repayments Received"], 2
            ),
            "Total Outstanding Amount": round(
                kpis["Total Outstanding Amount"], 2
            ),
            "Overdue Account Count": kpis["Overdue Account Count"],
            "Overdue Account Percentage": round(
                kpis["Overdue Account Percentage"], 2
            ),
            "High Risk Account Count": kpis["High Risk Account Count"]
        },
        "top_branches": analysis_results["branch_summary"]
        .nlargest(5, "Total_Loan_Amount")
        [["Branch_Name", "Total_Loan_Amount", "Loan_Count"]]
        .to_dict(orient="records"),
        "loan_categories": analysis_results["category_summary"].to_dict(
            orient="records"
        ),
        "risk_distribution": analysis_results["risk_distribution"].to_dict(
            orient="records"
        )
    }

    return json.dumps(context, separators=(",", ":"), default=str)


def generate_ai_response(prompt, max_tokens=120):
    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a banking financial analysis assistant. "
                        "Use only the supplied Python-calculated data. "
                        "Never invent, estimate, or recalculate financial figures. "
                        "Preserve all supplied numbers exactly. "
                        "All monetary values must be expressed in Indian Rupees "
                        "using the ₹ symbol, never $. "
                        "Total Loan Amount means the loan portfolio amount. "
                        "It is not total assets. "
                        "Outstanding Amount is not total liabilities. "
                        "Do not claim that profit, loss, assets, liabilities, "
                        "or net worth are available unless explicitly supplied. "
                        "If information is unavailable, clearly say so. "
                        "Answer the question directly and concisely. "
                        "Do not make loan approval decisions."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0,
                "num_ctx": 2048,
                "num_predict": max_tokens
            }
        )

        return response["message"]["content"]

    except Exception as e:
        return f"Unable to generate AI response. Error: {e}"


def generate_executive_summary(analysis_results):
    context = prepare_business_context(analysis_results)

    prompt = f"""
Prepare a short executive summary for a bank manager.

Use the following Python-calculated financial data:

{context}

Explain:
1. Overall loan portfolio performance.
2. Repayment and outstanding position.
3. Overdue and high-risk loan situation.
4. Three practical management recommendations.

Use the exact supplied figures.
Do not invent assets, liabilities, profit, loss, or net worth.
Use Indian Rupees for monetary amounts.
"""


    return generate_ai_response(prompt, max_tokens=200)


def answer_data_question(question, analysis_results):
    context = prepare_business_context(analysis_results)

    prompt = f"""
Answer the following question about the bank's financial data.

Question: {question}

Python-calculated financial data:
{context}

Give a direct answer.
Use exact figures from the supplied data.
Use Indian Rupees for monetary amounts.
If the requested information is unavailable, say so.
Do not invent figures.
"""

    return generate_ai_response(prompt, max_tokens=120)


def generate_insights(analysis_results):
    context = prepare_business_context(analysis_results)

    prompt = f"""
Provide five short financial insights and recommendations for a bank manager.

Python-calculated financial data:
{context}

Use only the supplied figures.
Use Indian Rupees for monetary amounts.
Do not invent financial statistics.
Keep recommendations practical and concise.
"""

    return generate_ai_response(prompt, max_tokens=200)
