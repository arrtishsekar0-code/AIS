from langdetect import detect
from textblob import TextBlob
from transformers import pipeline
from deep_translator import GoogleTranslator

# Load models once
emotion_model = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base"
)

def analyze_text(text):
    lang = detect(text)

    # Translate to English if needed
    translated = (
        GoogleTranslator(source='auto', target='en').translate(text)
        if lang != "en" else text
    )

    # Use TextBlob for sentiment (lighter)
    blob = TextBlob(translated)
    polarity = blob.sentiment.polarity
    sentiment_label = "POSITIVE" if polarity > 0 else "NEGATIVE"

    emotion = emotion_model(translated)[0]

    stress = "HIGH" if sentiment_label == "NEGATIVE" else "LOW"

    return {
        "original_text": text,
        "language": lang,
        "translated_text": translated,
        "sentiment": sentiment_label,
        "emotion": emotion["label"],
        "stress_level": stress
    }