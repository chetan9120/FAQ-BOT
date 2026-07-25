# search_tfidf.py
"""
TF-IDF based FAQ search for SupportAI.
Extends keyword search with semantic similarity using scikit-learn.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def build_tfidf_index(faqs):
    """
    Build a TF-IDF index from FAQ questions + keywords.
    
    Args:
        faqs (list): List of FAQ dictionaries.
    
    Returns:
        vectorizer (TfidfVectorizer), matrix (sparse), texts (list of str)
    """
    texts = [faq["question"] + " " + " ".join(faq["keywords"]) for faq in faqs]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(texts)
    return vectorizer, matrix, texts


def search_tfidf(faqs, query, top_k=3):
    """
    Search FAQs using TF-IDF cosine similarity.
    
    Args:
        faqs (list): List of FAQ dictionaries.
        query (str): User query string.
        top_k (int): Number of top results to return.
    
    Returns:
        list: Top matching FAQ dictionaries.
    """
    vectorizer, matrix, texts = build_tfidf_index(faqs)
    query_vec = vectorizer.transform([query])
    similarities = cosine_similarity(query_vec, matrix).flatten()

    # Rank by similarity score
    ranked_indices = similarities.argsort()[::-1][:top_k]
    results = [faqs[i] for i in ranked_indices if similarities[i] > 0]
    return results
