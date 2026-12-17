"""
DecodeLabs - AI Internship | Project 1: Rule-Based AI Chatbot
-------------------------------------------------------------
Architecture: IPO Model (Input -> Process -> Output)

Spec checklist:
  [x] INPUT LOOP     : continuous `while True` cycle
  [x] SANITIZATION   : handles case, whitespace and trailing punctuation
  [x] KNOWLEDGE BASE : dictionary with 5+ intents (O(1) lookup)
  [x] FALLBACK       : default response for unknown input via dict.get()
  [x] EXIT STRATEGY  : clean `break` on exit commands
"""

import string

BOT_NAME = "DecodeBot"

# ---------------------------------------------------------------
# KNOWLEDGE BASE: key = sanitized user input, value = bot reply
# ---------------------------------------------------------------
responses = {
    # Greetings
    "hello": "Hi there! How can I help you today?",
    "hi": "Hello! Nice to meet you.",
    "hey": "Hey! What's on your mind?",
    "good morning": "Good morning! Hope you have a productive day.",
    "good evening": "Good evening! How was your day?",

    # Small talk
    "how are you": "I'm just a bunch of if-else logic, but I'm running perfectly!",
    "what is your name": f"I'm {BOT_NAME}, a rule-based chatbot built at DecodeLabs.",
    "who are you": f"I'm {BOT_NAME}, your first AI project assistant.",
    "who created you": "I was built by an AI intern at DecodeLabs.",

    # Domain knowledge
    "what is ai": "AI (Artificial Intelligence) is the ability of machines to "
                  "perform tasks that normally need human intelligence.",
    "what is a chatbot": "A chatbot is a program that simulates conversation "
                         "with users through text or voice.",
    "what is rule based ai": "Rule-based AI follows explicit, hand-written "
                             "if-else rules instead of learning from data.",
    "what is decodelabs": "DecodeLabs is the company running this industrial "
                          "training program.",

    # Utility
    "help": "Try: hello, how are you, what is ai, what is a chatbot, "
            "what is your name, thanks. Type 'bye' to exit.",
    "thanks": "You're welcome!",
    "thank you": "Happy to help!",
}

# Kill-command set: any of these terminates the loop
EXIT_COMMANDS = {"bye", "exit", "quit", "goodbye", "q"}

FALLBACK = "I do not understand. Type 'help' to see what I can answer."


def sanitize(raw_text: str) -> str:
    """PHASE 1: normalize raw input (case, whitespace, punctuation)."""
    text = raw_text.lower().strip()
    text = text.strip(string.punctuation + " ")          # "Hello!!" -> "hello"
    return " ".join(text.split())                         # collapse inner spaces


def main() -> None:
    print(f"{BOT_NAME}: Hi! I'm {BOT_NAME}. Type 'help' for ideas or 'bye' to exit.")

    # THE HEARTBEAT: runs until the kill command
    while True:
        try:
            raw_input_text = input("You: ")
        except (EOFError, KeyboardInterrupt):             # Ctrl+D / Ctrl+C
            print(f"\n{BOT_NAME}: Goodbye! Have a great day!")
            break

        clean_input = sanitize(raw_input_text)

        # Empty input: just ask again
        if not clean_input:
            print(f"{BOT_NAME}: Please type something.")
            continue

        # EXIT STRATEGY
        if clean_input in EXIT_COMMANDS:
            print(f"{BOT_NAME}: Goodbye! Have a great day!")
            break

        # PROCESS + OUTPUT: lookup and fallback in one atomic operation
        reply = responses.get(clean_input, FALLBACK)
        print(f"{BOT_NAME}: {reply}")


if __name__ == "__main__":
    main()
