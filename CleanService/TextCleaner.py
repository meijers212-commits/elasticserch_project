import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize


class TextCleaner:
    def __init__(self):
        nltk.download("stopwords")
        nltk.download("punkt")
        nltk.download("punkt_tab")

    def clean_text(self, text):

        stop_words = set(stopwords.words("english"))

        tokens = word_tokenize(text.lower())

        filtered_tokens = [
            word for word in tokens if word.isalnum() and word not in stop_words
        ]

        filter_joind_text = " ".join(filtered_tokens)
        return filter_joind_text
