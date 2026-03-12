import nltk
import numpy as np
import random
import string

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

nltk.download('punkt')

# Load dataset
with open('data/chatbot.txt', 'r', errors='ignore') as f:
    raw = f.read().lower()

sent_tokens = nltk.sent_tokenize(raw)

# Text preprocessing
def preprocess(text):
    tokens = nltk.word_tokenize(text)
    return tokens


vectorizer = TfidfVectorizer(tokenizer=preprocess, stop_words='english')


def chatbot_response(user_input):

    sent_tokens.append(user_input)

    tfidf = vectorizer.fit_transform(sent_tokens)

    similarity = cosine_similarity(tfidf[-1], tfidf)

    idx = similarity.argsort()[0][-2]

    flat = similarity.flatten()
    flat.sort()

    score = flat[-2]

    if score == 0:
        response = "Sorry, I didn't understand that."
    else:
        response = sent_tokens[idx]

    sent_tokens.remove(user_input)

    return response