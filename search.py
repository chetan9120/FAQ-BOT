# search.py
"""
Search functions for FAQ Knowledge Base.
Now supports optional department/category filtering.
"""

def search_by_keyword(faqs, query, department=None):
    """
    Search FAQs by matching query words against keywords, question, and category.
    Case-insensitive. Results ranked by number of keyword hits.
    
    Args:
        faqs (list): List of FAQ dictionaries.
        query (str): User query string.
        department (str | None): Optional department/category filter.
    
    Returns:
        list: Matching FAQ dictionaries sorted by relevance.
    """
    query_words = query.lower().split()
    results = []

    for faq in faqs:
        # Apply department filter if provided
        if department and faq["category"].lower() != department.lower():
            continue

        text = (faq["question"] + " " + faq["category"] + " " + " ".join(faq["keywords"])).lower()
        hits = sum(1 for word in query_words if word in text)
        if hits > 0:
            results.append((hits, faq))

    # Sort by number of hits (descending)
    results.sort(key=lambda x: x[0], reverse=True)
    return [faq for _, faq in results]


def get_faq_by_id(faqs, faq_id):
    """
    Return FAQ by its unique ID, or None if not found.
    """
    for faq in faqs:
        if faq["id"] == faq_id:
            return faq
    return None


def get_faqs_by_category(faqs, category):
    """
    Return all FAQs belonging to a given category (case-insensitive).
    """
    category = category.lower()
    return [faq for faq in faqs if faq["category"].lower() == category]
