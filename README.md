# Rule-Based AI Chatbot

DecodeLabs AI Internship, Project 1.

A rule-based chatbot built on the IPO model (Input, Process, Output). It uses explicit rules instead of machine learning.

## Features

- Continuous `while True` input loop
- Input sanitization: lowercases, strips whitespace and trailing punctuation
- Dictionary knowledge base with 15 intents (greetings, small talk, AI topics, help)
- Fallback reply for unknown input using `dict.get()`
- Clean exit with `bye`, `exit`, `quit`, `goodbye` or `q`

## Run

```
python chatbot.py
```

Requires Python 3. No extra packages.

## Example

```
You: HELLO!!
DecodeBot: Hi there! How can I help you today?
You: what is AI?
DecodeBot: AI (Artificial Intelligence) is the ability of machines to perform tasks that normally need human intelligence.
You: bye
DecodeBot: Goodbye! Have a great day!
```
