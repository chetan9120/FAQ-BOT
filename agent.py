# agent.py
"""
SupportAI Conversational Agent (Task 4).
Combines keyword search, TF-IDF search, and LLM responses.
Implements confidence scoring and escalation to human support.
"""

from faqs import faqs
from search import search_by_keyword
from search_tfidf import search_tfidf
from llm import call_llm

def compute_confidence(keyword_matches, tfidf_matches, query):
    """
    Compute a simple confidence score based on matches.
    - Higher if both keyword and TF-IDF agree.
    - Lower if only one method finds a match.
    """
    if not keyword_matches and not tfidf_matches:
        return 0.0

    # If both methods agree on the same FAQ → higher confidence
    if keyword_matches and tfidf_matches and keyword_matches[0]["id"] == tfidf_matches[0]["id"]:
        return 0.8

    # If only one method finds a match → medium confidence
    return 0.4


def support_ai(query):
    """
    Main agent function.
    Takes a user query, searches FAQs, computes confidence, and generates a response.
    """
    keyword_matches = search_by_keyword(faqs, query)
    tfidf_matches = search_tfidf(faqs, query)

    confidence = compute_confidence(keyword_matches, tfidf_matches, query)

    if confidence == 0.0:
        return {
            "confidence": confidence,
            "faq": None,
            "response": (
                "I don't have information about that in my knowledge base.\n"
                "Would you like me to connect you with a human support agent?"
            )
        }

    # Pick best FAQ (prefer keyword match if available)
    faq_match = keyword_matches[0] if keyword_matches else tfidf_matches[0]

    try:
        response = call_llm(query, faq_match)
    except Exception as e:
        response = f"Error calling LLM → {e}"

    return {
        "confidence": confidence,
        "faq": faq_match["id"],
        "response": response
    }
