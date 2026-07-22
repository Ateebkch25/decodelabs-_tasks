#!/usr/bin/env python3
"""
Rule-Based AI Chatbot (with Hybrid LLM Fallback Demonstration)
Project 1 - AI Chatbot
"""

import random
import time

# Knowledge Base containing pre-defined intents/topics
# Mapping intent keywords to their respective responses
INTENT_KNOWLEDGE_BASE = {
    "greeting": [
        "Hello! I am your AI assistant. How can I help you today?",
        "Hi there! Welcome. What can I do for you?",
        "Greetings! How can I assist you on this fine day?"
    ],
    "help": [
        "I can help you with multiple tasks. Here are some topics you can ask me about:\n"
        "  - Greetings (say hi!)\n"
        "  - Help / Support (ask for help)\n"
        "  - Chatbot Features (ask about features)\n"
        "  - Identity (ask who I am or my version)\n"
        "  - Operating Hours / FAQ (ask about hours or FAQ)\n"
        "  - Exit (type 'exit', 'quit', or 'bye' to leave)"
    ],
    "features": [
        "My key features include:\n"
        "  1. Instant Rule-Based Intent Matching (extremely fast response times)\n"
        "  2. Input Sanitization (strips whitespace, handles case insensitivity)\n"
        "  3. Hybrid Fallback Architecture (simulates a Generative LLM for complex queries)\n"
        "  4. Clean Exit Strategy with polite farewells."
    ],
    "identity": [
        "I am 'Aegis-v1', a Hybrid AI Chatbot built in Python.\n"
        "I combine rule-based efficiency with simulated generative flexibility.",
        "My name is Aegis, your helpful rule-based assistant with a generative fallback layer."
    ],
    "hours": [
        "Our support hours are 24/7, but live human agents are available Monday to Friday, 9:00 AM - 5:00 PM EST.",
        "We are always open! You can interact with me anytime."
    ],
    "faq": [
        "Frequently Asked Questions:\n"
        "  Q: Is this bot connected to the internet?\n"
        "  A: No, I operate locally with a hybrid rule/simulated-LLM architecture.\n"
        "\n"
        "  Q: How do I exit?\n"
        "  A: Type 'exit', 'quit', or 'bye'."
    ]
}

# Mapping of keywords to intents for structured intent matching
KEYWORD_TO_INTENT = {
    # Greetings
    "hello": "greeting",
    "hi": "greeting",
    "hey": "greeting",
    "greetings": "greeting",
    "sup": "greeting",
    
    # Help / Support
    "help": "help",
    "support": "help",
    "commands": "help",
    "what can you do": "help",
    
    # Features
    "features": "features",
    "capabilities": "features",
    "functions": "features",
    
    # Identity
    "who are you": "identity",
    "name": "identity",
    "identity": "identity",
    "version": "identity",
    "what is your name": "identity",
    
    # Hours & FAQ
    "hours": "hours",
    "operating hours": "hours",
    "time": "hours",
    "faq": "faq",
    "frequently asked questions": "faq",
    "questions": "faq"
}

# Exit commands
EXIT_COMMANDS = {"exit", "quit", "bye", "goodbye"}


def sanitize_input(user_input: str) -> str:
    """
    Cleans the incoming user text by trimming leading/trailing whitespace
    and converting all characters to lowercase.
    """
    if not user_input:
        return ""
    return user_input.strip().lower()


def match_intent(sanitized_input: str) -> str:
    """
    Attempts to match the user's input to a known intent based on keywords.
    Returns the intent name if matched, otherwise returns None.
    """
    # Direct match or substring match in keywords
    for keyword, intent in KEYWORD_TO_INTENT.items():
        if keyword in sanitized_input:
            return intent
    return None


def get_rule_based_response(intent: str) -> str:
    """
    Retrieves a response from the knowledge base for a specific intent.
    """
    responses = INTENT_KNOWLEDGE_BASE.get(intent)
    if responses:
        return random.choice(responses)
    return "Intent matched, but no response was found."


def simulate_generative_llm(user_input: str) -> str:
    """
    Simulates a Generative LLM call when a rule match fails.
    Demonstrates how rule-based speed combines with generative flexibility
    by dynamically responding to the structure or context of the query.
    """
    # Simulate processing delay slightly to show LLM computation
    time.sleep(0.5) 
    
    # Analyze the input to make the simulated response feel dynamic and "generative"
    if "?" in user_input:
        return (
            f"[Generative LLM Response] It looks like you're asking a question about '{user_input.replace('?', '')}'. "
            f"While I don't have a direct rule for this, my generative layer suggests checking our general documentation "
            f"or asking about our 'features' or 'faq'!"
        )
    elif any(word in user_input for word in ["weather", "date", "news"]):
        return (
            f"[Generative LLM Response] You mentioned '{user_input}'. As a local rule-based hybrid bot, "
            f"I cannot fetch real-time external data like weather or news. However, I can help you with general chatbot topics!"
        )
    else:
        # Fallback handling inside the simulated LLM when the input is general and unmatched
        return (
            f"[Generative LLM Response] I received your input: '{user_input}'. "
            f"I couldn't find a direct rule-based match for this query. "
            f"How else can I assist you? Try typing 'help' to see my capabilities."
        )


def main():
    print("=" * 60)
    print("         Aegis-v1: Hybrid Rule-Based & AI Chatbot")
    print("=" * 60)
    print("Type 'help' to see what I can do, or 'exit' to quit.")
    print("Status: Online | Latency: ~1ms (Rule-based) / ~500ms (LLM fallback)")
    print("-" * 60)
    
    while True:
        try:
            # Capture user input
            raw_input = input("\nYou: ")
            
            # Sanitize the input
            cleaned_input = sanitize_input(raw_input)
            
            # Check for exit commands
            if cleaned_input in EXIT_COMMANDS:
                print("\nBot: Thank you for chatting! Goodbye and have a great day!")
                break
                
            # Handle empty input
            if not cleaned_input:
                print("Bot: (I didn't hear anything. Please type something!)")
                continue
                
            # Attempt rule-based matching
            intent = match_intent(cleaned_input)
            
            if intent:
                # Rule-based response found (Instant)
                response = get_rule_based_response(intent)
                print(f"Bot [Rule-Based]: {response}")
            else:
                # Fallback to simulated Generative LLM
                print("Bot [Analyzing via LLM Fallback...]")
                response = simulate_generative_llm(raw_input)
                print(f"Bot: {response}")
                
        except (KeyboardInterrupt, SystemExit):
            print("\nBot: Session interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"\nBot: An error occurred: {e}")
            break


if __name__ == "__main__":
    main()
