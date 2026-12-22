# Anjan AI Assistant 🤖

A small rule-based chatbot built in Python by **Anjan Halder** as part of his journey to become an AI Engineer.

## What it does
- Matches keywords in your question against a dictionary of answers (Bengali + English)
- Keeps the conversation going in a loop until you type `bye`
- Tells the current time and date (`time` / `সময়`, `date` / `তারিখ`)
- Works as a calculator (`25 + 15`)
- Coin toss (`toss` / `টস`) and random password generator (`password` / `পাসওয়ার্ড`)
- If it doesn't know an answer, it asks you to teach it — and saves it permanently in `brain.json`, so it remembers after restarting

## Concepts used
- Dictionaries, `input()` and `.lower()`, `for` / `while` loops, the `in` operator
- Boolean flags (`found = False / True`)
- OOP: a reusable `ChatBot` class (`__init__`, `self`, methods) shared by the terminal and GUI versions
- Error handling with `try/except` (missing/corrupt `brain.json`, division by zero)
- JSON file reading/writing (`json.load` / `json.dump`)
- `datetime` formatting, `try/except`, generator expressions with `any()`

## Project structure
- `chatbot.py` — the `ChatBot` class (all the logic)
- `main.py` — terminal chat loop
- `gui.py` — Tkinter desktop window

## Desktop GUI
A Tkinter window version with a chat box, input field and "পাঠাও" button — unknown questions open a pop-up so you can teach the bot a new answer.

![Anjan AI Assistant GUI](gui-preview.png)

## Run it
```bash
python main.py   # terminal version
python gui.py    # desktop window version (needs tkinter)
```

On Fedora: `sudo dnf install python3-tkinter`

Try: `hello python`, `time`, `25 + 15`, then an unknown question like `weather` and teach it something new. Restart it and ask again — it remembers. Type `bye` to exit.
