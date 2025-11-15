from flask import Flask, render_template, request
from textblob import TextBlob

app = Flask(__name__)

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = round(blob.sentiment.polarity, 3)
    if polarity > 0.05:
        sentiment = "Positive"
        emoji = "😊"
    elif polarity < -0.05:
        sentiment = "Negative"
        emoji = "😞"
    else:
        sentiment = "Neutral"
        emoji = "😐"
    return sentiment, polarity, emoji

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    polarity = None
    emoji = ""
    text = ""
    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        if text:
            result, polarity, emoji = analyze_sentiment(text)
    return render_template('index.html', text=text, sentiment=result, polarity=polarity, emoji=emoji)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
