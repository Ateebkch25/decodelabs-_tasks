# Project 1: Rule-Based AI Chatbot in Python

Welcome to **Aegis-v1**, a Hybrid Rule-Based & Simulated AI Chatbot built in Python. This project demonstrates a hybrid architecture combining fast, local rule-based intent matching with a fallback simulated Generative LLM layer for queries that do not match existing templates.

---

## Features

1. **Continuous Input Loop**: Stays active, allowing you to ask multiple questions, until you type an exit command.
2. **Input Sanitization**: Automatically trims leading/trailing whitespace (`strip()`) and normalizes all characters to lowercase (`lower()`) to ensure robust keyword matching.
3. **Structured Knowledge Base**: Maps 5+ distinct intents/topics (greetings, help/support, features, identity, operating hours, FAQ) to specific context-aware responses.
4. **Exit Strategy**: Recognizes commands like `exit`, `quit`, `bye`, and `goodbye`, terminating the session with a polite farewell.
5. **Hybrid Architecture Demonstration**: If a rule-based check fails, the query is passed to a simulated Generative LLM fallback function that dynamically responds to the input's content (e.g., recognizing question marks or detecting topics like weather).

---

## Project Structure

*   `chatbot.py`: The main Python script implementing the chatbot.
*   `README.md`: Project documentation and execution instructions.

---

## Execution Instructions

Follow these simple steps to run the chatbot:

### Prerequisites
Make sure you have Python 3.6 or higher installed on your system. You can check your version by running:
```bash
python --version
```

### Steps to Run

1. Open your terminal or Command Prompt.
2. Navigate to the project directory:
   ```bash
   cd c:\GitHub\decodelabs_tasks\Project1
   ```
3. Run the Python script:
   ```bash
   python chatbot.py
   ```

---

## Sample Chat Session

Below is an example of an interactive session with the Aegis-v1 chatbot:

```text
============================================================
         Aegis-v1: Hybrid Rule-Based & AI Chatbot
============================================================
Type 'help' to see what I can do, or 'exit' to quit.
Status: Online | Latency: ~1ms (Rule-based) / ~500ms (LLM fallback)
------------------------------------------------------------

You: Hello!
Bot [Rule-Based]: Hi there! Welcome. What can I do for you?

You:   HeLp
Bot [Rule-Based]: I can help you with multiple tasks. Here are some topics you can ask me about:
  - Greetings (say hi!)
  - Help / Support (ask for help)
  - Chatbot Features (ask about features)
  - Identity (ask who I am or my version)
  - Operating Hours / FAQ (ask about hours or FAQ)
  - Exit (type 'exit', 'quit', or 'bye' to leave)

You: what are your features?
Bot [Rule-Based]: My key features include:
  1. Instant Rule-Based Intent Matching (extremely fast response times)
  2. Input Sanitization (strips whitespace, handles case insensitivity)
  3. Hybrid Fallback Architecture (simulates a Generative LLM for complex queries)
  4. Clean Exit Strategy with polite farewells.

You: What is your version?
Bot [Rule-Based]: I am 'Aegis-v1', a Hybrid AI Chatbot built in Python.
I combine rule-based efficiency with simulated generative flexibility.

You: What is the weather like today?
Bot [Analyzing via LLM Fallback...]
Bot: [Generative LLM Response] You mentioned 'What is the weather like today?'. As a local rule-based hybrid bot, I cannot fetch real-time external data like weather or news. However, I can help you with general chatbot topics!

You: How does quantum computing work?
Bot [Analyzing via LLM Fallback...]
Bot: [Generative LLM Response] It looks like you're asking a question about ' How does quantum computing work'. While I don't have a direct rule for this, my generative layer suggests checking our general documentation or asking about our 'features' or 'faq'!

You: quit
Bot: Thank you for chatting! Goodbye and have a great day!
```
