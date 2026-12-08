
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load the knowledge base
def load_knowledge_base():
    file_path = Path(__file__).parent / "knowledge_base.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


# Load knowledge and prepare the NLP model
knowledge_base = load_knowledge_base()

documents = [
    entry["question"] + " " + " ".join(entry["keywords"])
    for entry in knowledge_base
]

vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
knowledge_vectors = vectorizer.fit_transform(documents)


# Find the most relevant answer
def get_answer(user_question):

    user_vector = vectorizer.transform([user_question])

    similarities = cosine_similarity(
        user_vector,
        knowledge_vectors
    )[0]

    best_match_index = similarities.argmax()
    best_score = similarities[best_match_index]

    # Sort scores to compare the two best matches
    sorted_scores = sorted(similarities, reverse=True)

    second_best_score = (
        sorted_scores[1] if len(sorted_scores) > 1 else 0
    )

    # Reject irrelevant or ambiguous questions
    if best_score < 0.30:
        return "Sorry, I couldn't find a relevant answer in my Python knowledge base."

    if best_score - second_best_score < 0.05:
        return "I'm not sure which Python concept you're asking about. Could you rephrase your question?"

    return knowledge_base[best_match_index]["answer"]
