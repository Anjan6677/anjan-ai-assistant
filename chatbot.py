"""Anjan AI Assistant-এর মূল ChatBot class।

Terminal (main.py) আর GUI (gui.py) দুটোই এই একই class ব্যবহার করে।
"""

import json
import random
import string
from datetime import datetime


class ChatBot:
    def __init__(self, file_name="brain.json"):
        self.file_name = file_name
        try:
            with open(self.file_name, "r", encoding="utf-8") as file:
                self.answers = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            self.answers = {
                "hello": "হ্যালো! আমি Anjan AI Assistant।",
                "python": "Python হলো AI শেখার সেরা ভাষা।",
                "ai": "AI মানে Artificial Intelligence।",
                "biryani": "বিরিয়ানি আমারও খুব পছন্দের খাবার!",
                "linux": "Linux হলো ডেভেলপারদের জন্য দারুণ একটি অপারেটিং সিস্টেম।"
            }

    def save(self):
        with open(self.file_name, "w", encoding="utf-8") as file:
            json.dump(self.answers, file, ensure_ascii=False, indent=4)

    def learn(self, question, new_answer):
        self.answers[question.lower().strip()] = new_answer.strip()
        self.save()

    def respond(self, question):
        q = question.lower().strip()

        if "time" in q or "সময়" in q:
            return f"এখন সময় হলো: {datetime.now().strftime('%I:%M %p')}"

        elif "date" in q or "তারিখ" in q:
            return f"আজকের তারিখ হলো: {datetime.now().strftime('%d %B, %Y')}"

        elif "toss" in q or "coin" in q or "টস" in q:
            result = random.choice(["হেড (Heads)", "টেইল (Tails)"])
            return f"কয়েন টসে উঠেছে: {result}"

        elif "password" in q or "পাসওয়ার্ড" in q:
            characters = string.ascii_letters + string.digits + "@#$%"
            password = "".join(random.choice(characters) for _ in range(10))
            return f"তোমার জন্য ১০ অক্ষরের নতুন পাসওয়ার্ড: {password}"

        elif any(op in q for op in ["+", "-", "*", "/"]) and any(char.isdigit() for char in q):
            try:
                allowed_chars = "0123456789+-*/.() "
                expression = "".join(char for char in q if char in allowed_chars)
                result = eval(expression)
                return f"ফলাফল হলো: {result}"
            except ZeroDivisionError:
                return "শূন্য দিয়ে ভাগ করা যায় না!"
            except Exception:
                return "দুঃখিত, অংকটি বুঝতে পারিনি। এভাবে লেখো: 25 + 15"

        else:
            matched_answers = [self.answers[k] for k in self.answers if k in q]
            if matched_answers:
                return "\n".join(matched_answers)
            return None

