import pandas as pd

def calculate_business_metrics(df):
    

    total_sales = int(df["sales"].sum())
    total_returns = int(df["returns"].sum())

    total_revenue = int((df["sales"] * df["price"]).sum())
    total_cost = int((df["sales"] * df["manufacturing_cost"]).sum())

    total_profit = int(total_revenue - total_cost)

    roi = round((total_profit / total_cost) * 100, 2) if total_cost > 0 else 0.0

    return {
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "roi": roi,
        "total_returns": total_returns
    }

def generate_review_summary(df):
    """
    Creates a short NLP-style summary
    """

    positive_reviews = (
        df[df["sentiment"] == "Positive"]["review_text"]
        .head(5)
        .tolist()
    )

    negative_reviews = (
        df[df["sentiment"] == "Negative"]["review_text"]
        .head(5)
        .tolist()
    )

    if len(positive_reviews) > len(negative_reviews):
        overall = "Customer feedback is largely positive with strong satisfaction levels."
    elif len(negative_reviews) > len(positive_reviews):
        overall = "Customers report multiple issues that require immediate improvement."
    else:
        overall = "Customer sentiment is mixed with both strengths and weaknesses."

    return {
        "overall": overall,
        "likes": positive_reviews,
        "dislikes": negative_reviews
    }

def generate_business_insights(df, metrics):
    """
    Generates actionable business recommendations
    """

    insights = []

    positive_count = int(df["sentiment"].value_counts().get("Positive", 0))
    negative_count = int(df["sentiment"].value_counts().get("Negative", 0))

    if metrics["roi"] > 35:
        insights.append("High ROI indicates strong profitability. Consider scaling production.")

    if metrics["roi"] < 15:
        insights.append("Low ROI suggests cost optimization or pricing strategy review.")

    if metrics["total_returns"] > 300:
        insights.append("High return volume detected. Improve quality control and packaging.")

    if negative_count > positive_count:
        insights.append("Negative sentiment outweighs positive feedback. Product improvements are required.")

    if positive_count > negative_count:
        insights.append("Positive customer sentiment can be leveraged for marketing campaigns.")

    insights.append("Introduce loyalty offers or bundled pricing to improve repeat sales.")

    return insights

def prepare_graph_data(df):
    """
    Prepares chart data (lists only)
    """

    profit_per_entry = (
        (df["price"] - df["manufacturing_cost"]) * df["sales"]
    ).astype(int).tolist()

    return {
        "sales": df["sales"].astype(int).tolist(),
        "returns": df["returns"].astype(int).tolist(),
        "profit": profit_per_entry
    }