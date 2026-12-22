import json
import random
import string
import tkinter as tk
from tkinter import scrolledtext, simpledialog
from datetime import datetime

file_name = "brain.json"

# নিরাপদ উপায়ে JSON ফাইল লোড করা
try:
    with open(file_name, "r", encoding="utf-8") as file:
        answers = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    answers = {
        "hello": "হ্যালো! আমি Anjan AI Assistant।",
        "python": "Python হলো AI শেখার সেরা ভাষা।",
        "ai": "AI মানে Artificial Intelligence।",
        "biryani": "বিরিয়ানি আমারও খুব পছন্দের খাবার!",
        "linux": "Linux হলো ডেভেলপারদের জন্য দারুণ একটি অপারেটিং সিস্টেম।"
    }

# চ্যাটবটের মূল লজিক ফাংশন
def get_bot_response(question):
    q = question.lower().strip()
    
    if q == "bye":
        window.after(1000, window.destroy)
        return "বিদায়! আবার কথা হবে।"
        
    elif "time" in q or "সময়" in q:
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
        matched_answers = [answers[k] for k in answers if k in q]
        if matched_answers:
            return "\n".join(matched_answers)
        else:
            # উত্তর না জানলে পপ-আপ বক্সে নতুন উত্তর শেখা
            new_answer = simpledialog.askstring(
                "নতুন উত্তর শেখাও", 
                f"'{question}'-এর উত্তর আমি জানি না।\nতুমি কি আমাকে উত্তরটা শিখিয়ে দেবে?"
            )
            if new_answer and new_answer.strip():
                answers[q] = new_answer.strip()
                with open(file_name, "w", encoding="utf-8") as file:
                    json.dump(answers, file, ensure_ascii=False, indent=4)
                return "ধন্যবাদ! আমি নতুন উত্তরটি স্থায়ীভাবে শিখে নিয়েছি।"
            return "দুঃখিত, এটা আমি এখনো জানি না।"

# মেসেজ পাঠানোর ফাংশন
def send_message(event=None):
    user_text = entry_box.get()
    if not user_text.strip():
        return
        
    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, f"তুমি: {user_text}\n", "user")
    entry_box.delete(0, tk.END)
    
    bot_reply = get_bot_response(user_text)
    chat_area.insert(tk.END, f"Anjan AI: {bot_reply}\n\n", "bot")
    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)

# মূল অ্যাপ উইন্ডো তৈরি
window = tk.Tk()
window.title("Anjan AI Assistant 🤖")
window.geometry("460x540")
window.configure(bg="#1e1e2e")

# চ্যাট দেখানোর স্ক্রলযোগ্য বক্স
chat_area = scrolledtext.ScrolledText(
    window, wrap=tk.WORD, bg="#282a36", fg="#f8f8f2", 
    font=("Noto Sans Bengali", 11), state=tk.DISABLED, padx=10, pady=10
)
# chat_area নিচে input_frame-এর পরে pack করা হয়েছে,
# নাহলে expand=True পুরো জায়গা নিয়ে input box লুকিয়ে ফেলে

# ইউজার ও বটের লেখার আলাদা রঙ
chat_area.tag_config("user", foreground="#8be9fd", font=("Noto Sans Bengali", 11, "bold"))
chat_area.tag_config("bot", foreground="#50fa7b", font=("Noto Sans Bengali", 11))

# নিচের ইনপুট বক্স ও বাটনের ফ্রেম
input_frame = tk.Frame(window, bg="#1e1e2e")
input_frame.pack(side=tk.BOTTOM, padx=12, pady=(0, 12), fill=tk.X)
chat_area.pack(padx=12, pady=12, fill=tk.BOTH, expand=True)

entry_box = tk.Entry(
    input_frame, bg="#44475a", fg="#ffffff", 
    insertbackground="white", font=("Noto Sans Bengali", 12)
)
entry_box.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6, padx=(0, 8))
entry_box.bind("<Return>", send_message)

send_btn = tk.Button(
    input_frame, text="পাঠাও", command=send_message, 
    bg="#6272a4", fg="white", font=("Noto Sans Bengali", 11, "bold"), padx=14, pady=4
)
send_btn.pack(side=tk.RIGHT)

# শুরুতে স্বাগতম মেসেজ
chat_area.config(state=tk.NORMAL)
chat_area.insert(tk.END, "Anjan AI: নমস্কার! আমি Anjan AI Assistant। কীভাবে সাহায্য করতে পারি?\n\n", "bot")
chat_area.config(state=tk.DISABLED)

window.mainloop()
