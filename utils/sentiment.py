import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

nltk.download('vader_lexicon')
sia = SentimentIntensityAnalyzer()

def analyze_sentiment(df):
    """
    Adds sentiment score and sentiment label to dataframe
    """

    df['sentiment_score'] = df['review_text'].apply(
        lambda x: sia.polarity_scores(str(x))['compound']
    )

    def label(score):
        if score >= 0.05:
            return "Positive"
        elif score <= -0.05:
            return "Negative"
        else:
            return "Neutral"

    df['sentiment'] = df['sentiment_score'].apply(label)

    stats = df['sentiment'].value_counts(normalize=True) * 100

    return {
        "Positive": round(stats.get("Positive", 0), 2),
        "Neutral": round(stats.get("Neutral", 0), 2),
        "Negative": round(stats.get("Negative", 0), 2)
    }
