"""Desktop GUI version: Tkinter window + chatbot.py-এর ChatBot class।"""

import tkinter as tk
from tkinter import scrolledtext, simpledialog

from chatbot import ChatBot

bot = ChatBot()


def get_bot_response(question):
    """ChatBot class থেকে উত্তর নেয়; না জানলে pop-up দিয়ে শেখে।"""
    if question.lower().strip() == "bye":
        window.after(1000, window.destroy)
        return "বিদায়! আবার কথা হবে।"

    reply = bot.respond(question)
    if reply is not None:
        return reply

    new_answer = simpledialog.askstring(
        "নতুন উত্তর শেখাও",
        f"'{question}'-এর উত্তর আমি জানি না।\nতুমি কি আমাকে উত্তরটা শিখিয়ে দেবে?"
    )
    if new_answer and new_answer.strip():
        bot.learn(question, new_answer)
        return "ধন্যবাদ! আমি নতুন উত্তরটি স্থায়ীভাবে শিখে নিয়েছি।"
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
