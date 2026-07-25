# demo_agent.py
"""
Demo script for Task 4.
Runs the full SupportAI conversational agent loop.
"""

from agent import support_ai

def run_demo():
    print("╔══════════════════════════════════════════╗")
    print("║       SupportAI — Helpdesk Agent         ║")
    print("║   Type 'quit' to exit | 'help' for cmds  ║")
    print("╚══════════════════════════════════════════╝")

    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["quit", "exit"]:
            print("Thank you for using SupportAI. Goodbye!")
            break

        result = support_ai(user_input)
        faq_id = result["faq"] if result["faq"] else "None"
        print(f"\nSupportAI [confidence: {result['confidence']:.2f}, faq: {faq_id}]:")
        print(result["response"])

if __name__ == "__main__":
    run_demo()
