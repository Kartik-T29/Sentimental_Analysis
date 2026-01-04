from flask import Flask, render_template, request, jsonify
import pandas as pd
import os

from utils.sentiment import analyze_sentiment
from utils.insights import (
    calculate_business_metrics,
    generate_review_summary,
    generate_business_insights,
    prepare_graph_data
)

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["file"]
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    df = pd.read_csv(path)

    # Sentiment analysis
    sentiment_stats = analyze_sentiment(df)

    # Business analytics
    business_metrics = calculate_business_metrics(df)
    review_summary = generate_review_summary(df)
    business_insights = generate_business_insights(df, business_metrics)
    graph_data = prepare_graph_data(df)

    return jsonify({
        "sentiment_stats": sentiment_stats,
        "business_metrics": business_metrics,
        "review_summary": review_summary,
        "business_insights": business_insights,
        "graph_data": graph_data
    })

if __name__ == "__main__":
    app.run(debug=True)
