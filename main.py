"""Terminal version: ChatBot class দিয়ে কথা বলার loop।"""

from chatbot import ChatBot


if __name__ == "__main__":
    bot = ChatBot()

    while True:
        question = input("তোমার প্রশ্ন লেখো: ")

        if question.lower().strip() == "bye":
            print("বিদায়! আবার কথা হবে।")
            break

        if not question.strip():
            continue

        reply = bot.respond(question)

        if reply is not None:
            print(reply)
        else:
            print("দুঃখিত, এটা আমি এখনো জানি না।")
            new_answer = input("তুমি কি আমাকে এই প্রশ্নটার উত্তর শিখিয়ে দেবে? (উত্তর লেখো অথবা 'no' লেখো): ")

            if new_answer.lower().strip() != "no" and new_answer.strip():
                bot.learn(question, new_answer)
                print("ধন্যবাদ! আমি নতুন উত্তরটি স্থায়ীভাবে শিখে নিয়েছি।")
