# llm.py
"""
OpenRouter API integration for SupportAI.
Provides a helper function to query the LLM and return responses.
"""

import os
import requests
from dotenv import load_dotenv
load_dotenv()
# Recommended model
MODEL = "openai/gpt-4o-mini"

def call_llm(prompt, faq_context=None):
    """
    Call the OpenRouter API with a user prompt and optional FAQ context.
    
    Args:
        prompt (str): The user’s question or input.
        faq_context (dict | None): Optional FAQ entry (with 'question' and 'answer')
                                   to ground the response.
    
    Returns:
        str: The generated LLM response text.
    """
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("Missing OpenRouter API key. Set OPENROUTER_API_KEY in environment.")

    # Build the message context
    messages = [
        {"role": "system", "content": "You are SupportAI, a helpful FAQ assistant."},
        {"role": "user", "content": prompt}
    ]

    if faq_context:
        messages.append({
            "role": "system",
            "content": f"Ground your answer in this FAQ:\nQ: {faq_context['question']}\nA: {faq_context['answer']}"
        })

    # Make the API request
    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": messages
        }
    )

    if response.status_code != 200:
        raise RuntimeError(f"OpenRouter API error: {response.status_code} {response.text}")

    data = response.json()
    return data["choices"][0]["message"]["content"]
