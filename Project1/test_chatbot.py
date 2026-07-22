#!/usr/bin/env python3
"""
Test suite for Project 1: Rule-Based AI Chatbot.
Verifies all project requirements are met.
"""

import sys
from chatbot import (
    sanitize_input,
    match_intent,
    get_rule_based_response,
    simulate_generative_llm,
    EXIT_COMMANDS
)

def run_tests():
    print("Running Automated Chatbot Tests...")
    print("-" * 50)
    
    # 1. Test Input Sanitization
    print("Testing Input Sanitization...")
    assert sanitize_input("  Hello  ") == "hello", "Failed: Trimming whitespace or case mapping"
    assert sanitize_input("HELP\n") == "help", "Failed: Handling newlines or capitals"
    assert sanitize_input("") == "", "Failed: Handling empty string"
    print("[OK] Input Sanitization matches specification.")

    # 2. Test Intent Matching (Knowledge Base has at least 5 intents)
    print("\nTesting Intent Matching...")
    intents = ["greeting", "help", "features", "identity", "hours", "faq"]
    
    # Check that we match keywords correctly
    assert match_intent("hello there") == "greeting"
    assert match_intent("give me some help") == "help"
    assert match_intent("what are your capabilities?") == "features"
    assert match_intent("who are you?") == "identity"
    assert match_intent("what are the operating hours?") == "hours"
    assert match_intent("show me the faq") == "faq"
    
    print(f"[OK] Keyword matching matches {len(intents)} distinct intents.")

    # 3. Test Knowledge Base Responses
    print("\nTesting Knowledge Base Retrieval...")
    for intent in intents:
        response = get_rule_based_response(intent)
        assert isinstance(response, str) and len(response) > 0, f"Failed: response for intent {intent}"
    print("[OK] Knowledge base successfully maps all intents to valid responses.")

    # 4. Test Exit Strategy Commands
    print("\nTesting Exit Strategy Commands...")
    for cmd in ["exit", "quit", "bye", "goodbye"]:
        assert sanitize_input(cmd) in EXIT_COMMANDS, f"Failed to match exit command: {cmd}"
    print("[OK] Exit strategy commands correctly recognized.")

    # 5. Test Hybrid Architecture Fallback (LLM Simulation)
    print("\nTesting Hybrid Architecture LLM Fallback...")
    unmatched_query = "explain how the solar system formed"
    response = simulate_generative_llm(unmatched_query)
    print(f"Unmatched Query: '{unmatched_query}'")
    print(f"Response: '{response}'")
    assert "[Generative LLM Response]" in response, "Failed: Simulated LLM flag not found in fallback response"
    print("[OK] Hybrid Fallback simulates LLM dynamically.")

    print("\n" + "=" * 50)
    print("All tests PASSED successfully!")
    print("=" * 50)

if __name__ == "__main__":
    run_tests()
