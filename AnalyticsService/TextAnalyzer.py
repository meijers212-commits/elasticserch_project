from collections import Counter
# Import dependencies 
import nltk 
from nltk.sentiment.vader import SentimentIntensityAnalyzer 
import os

class TextAnalyzer:

    def __init__(self):
        nltk.download('vader_lexicon', quiet=True)
        self.sen = SentimentIntensityAnalyzer()
        self.wappen_path = os.path.join('weapons.txt')

    def get_most_common_wodrs_in_text(self,text):
        
        top_10_wodrs = Counter(text.split()).most_common(10)

        return [word[0] for word in top_10_wodrs]

    def get_emotions_in_text(self,text):

        if not text:
            return []
        
        Score = self.sen.polarity_scores(text) 
        
        compound = Score['compound'] 

        if compound >= 0.5:
            return 'positive'
        
        if compound <= (- 0.4999):
            return 'negative'
        
        else:
            return 'neutral'
            
    def get_wappen_list(self):

        if not os.path.exists(self.wappen_path):
            print(f"Error: Folder {self.wappen_path} not found.")
            return []
        
        with open(self.wappen_path, 'r', encoding='utf-8-sig') as file:
            return [line.strip().lower() for line in file if line.strip()]


    def get_wappens_in_text(self,text,wappen_list):

        text_words = set(text.lower().split())

        wappen_in_text = [wappen for wappen in wappen_list if wappen in text_words]

        return wappen_in_text 


