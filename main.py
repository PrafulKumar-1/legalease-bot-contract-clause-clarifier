import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import random

# Download necessary NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

# Sample contract clause definitions (knowledge base)
contract_clauses = {
    "Force Majeure": "A clause that excuses a party from liability if an event beyond their control prevents them from fulfilling their contractual obligations.",
    "Confidentiality": "An agreement to protect sensitive information shared between parties.",
    "Indemnification": "A promise to protect another party from financial loss or damage.",
    "Termination": "The conditions under which a contract can be ended before its natural expiration.",
    "Governing Law": "Specifies the jurisdiction whose laws will govern the contract.",
    "Arbitration": "A method of resolving disputes outside of court, using a neutral arbitrator.",
    "Entire Agreement": "States that the written contract is the complete and final agreement between the parties."
}

# Preprocessing function
def preprocess(text):
    text = text.lower()
    return text

# Response generation function
def respond(user_query):
    user_query = preprocess(user_query)
    corpus = list(contract_clauses.values()) + [user_query]
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(corpus)
    similarity_scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1])
    best_match_index = similarity_scores.argmax()
    best_match_score = similarity_scores[0, best_match_index]

    if best_match_score > 0.2: # Adjust threshold as needed
        clause_name = list(contract_clauses.keys())[best_match_index]
        return f"The clause you're asking about seems related to '{clause_name}'. Here's the definition: {contract_clauses[clause_name]}"
    else:
        return "I'm sorry, I don't have information about that specific clause. Please try rephrasing your question or consult a legal professional."

# Example usage (no user input required)
queries = [
    "What is force majeure?",
    "Explain confidentiality.",
    "Tell me about indemnification.",
    "What happens when a contract terminates?",
    "What law governs this contract?",
    "How does arbitration work?",
    "What is an entire agreement clause?",
    "What is a warranty?",
    "Explain the concept of 'act of god'."
]

for query in queries:
    response = respond(query)
    print(f"Question: {query}")
    print(f"Answer: {response}\n")