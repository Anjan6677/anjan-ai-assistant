import json
import random
import string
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

while True:
    question = input("তোমার প্রশ্ন লেখো: ").lower()
    
    if question == "bye":
        print("বিদায়! আবার কথা হবে।")
        break
        
    elif "time" in question or "সময়" in question:
        current_time = datetime.now().strftime("%I:%M %p")
        print(f"এখন সময় হলো: {current_time}")
        
    elif "date" in question or "তারিখ" in question:
        current_date = datetime.now().strftime("%d %B, %Y")
        print(f"আজকের তারিখ হলো: {current_date}")
        
    elif "toss" in question or "coin" in question or "টস" in question:
        result = random.choice(["হেড (Heads)", "টেইল (Tails)"])
        print(f"কয়েন টসে উঠেছে: {result}")
        
    elif "password" in question or "পাসওয়ার্ড" in question:
        characters = string.ascii_letters + string.digits + "@#$%"
        password = "".join(random.choice(characters) for _ in range(10))
        print(f"তোমার জন্য ১০ অক্ষরের নতুন পাসওয়ার্ড: {password}")
        
    elif any(op in question for op in ["+", "-", "*", "/"]) and any(char.isdigit() for char in question):
        try:
            allowed_chars = "0123456789+-*/.() "
            expression = "".join(char for char in question if char in allowed_chars)
            result = eval(expression)
            print(f"ফলাফল হলো: {result}")
        except ZeroDivisionError:
            print("শূন্য দিয়ে ভাগ করা যায় না!")
        except Exception:
            print("দুঃখিত, অংকটি বুঝতে পারিনি। এভাবে লেখো: 25 + 15")
            
    else:
        found = False
        for keyword in answers:
            if keyword in question:
                print(answers[keyword])
                found = True
                
        if not found:
            print("দুঃখিত, এটা আমি এখনো জানি না।")
            new_answer = input("তুমি কি আমাকে এই প্রশ্নটার উত্তর শিখিয়ে দেবে? (উত্তর লেখো অথবা 'no' লেখো): ")
            
            if new_answer.lower() != "no":
                answers[question] = new_answer
                with open(file_name, "w", encoding="utf-8") as file:
                    json.dump(answers, file, ensure_ascii=False, indent=4)
                print("ধন্যবাদ! আমি নতুন উত্তরটি স্থায়ীভাবে শিখে নিয়েছি।")
