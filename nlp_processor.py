import re
import nltk
from textblob import TextBlob

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Download required NLP resources
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)


# Initialize NLP components
stop_words = set(stopwords.words("english"))
lemmatizer = WordNetLemmatizer()


# Text Preprocessing
def preprocess_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z\s]', '', text)

    words = text.split()

    words = [
        word for word in words
        if word not in stop_words
    ]

    words = [
        lemmatizer.lemmatize(word)
        for word in words
    ]

    return words


# Sentiment Analysis
def analyze_sentiment(text):

    analysis = TextBlob(text)

    polarity = analysis.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"

    elif polarity < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return {
        "sentiment": sentiment,
        "polarity": polarity
    }
from collections import Counter

def extract_keywords(text, top_n=5):
    words = preprocess_text(text)

    word_frequency = Counter(words)

    keywords = word_frequency.most_common(top_n)

    return [word for word, frequency in keywords]

import re
from collections import Counter

def summarize_text(text, sentence_count=3):

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    if len(sentences) <= sentence_count:
        return text

    words = preprocess_text(text)

    word_frequency = Counter(words)

    sentence_scores = {}

    for sentence in sentences:

        sentence_words = preprocess_text(sentence)

        score = sum(
            word_frequency[word]
            for word in sentence_words
        )

        sentence_scores[sentence] = score / (len(sentence_words) + 1)

    important_sentences = sorted(
        sentence_scores,
        key=sentence_scores.get,
        reverse=True
    )[:sentence_count]

    summary = [
        sentence for sentence in sentences
        if sentence in important_sentences
    ]

    return " ".join(summary)