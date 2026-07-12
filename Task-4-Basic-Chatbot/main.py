"""
==============================================================
          CODEALPHA PYTHON PROGRAMMING INTERNSHIP
                 TASK 4 - BASIC CHATBOT
==============================================================

Developed By : VENKAT THOSHISH KRISHNA

Description:
-------------
This project is a simple rule-based chatbot developed
using Python. The chatbot responds to predefined user
messages and continues chatting until the user exits.

Features:
---------
✔ Greets the user
✔ Responds to common questions
✔ Rule-based responses
✔ Case-insensitive input
✔ Exit using 'bye', 'exit', or 'quit'
✔ Beginner-friendly implementation

Concepts Used:
--------------
• Functions
• if-elif-else Statements
• While Loop
• String Handling
• User Input/Output

==============================================================
"""


# ------------------------------------------------------------
# Chatbot Function
# ------------------------------------------------------------

def chatbot():

    print("=" * 60)
    print("             🤖 BASIC CHATBOT 🤖")
    print("=" * 60)

    print("\nHello! I am your Python Chatbot.")
    print("Type 'bye', 'exit', or 'quit' to end the chat.\n")

    while True:

        user = input("You : ").lower().strip()

        if user in ["hello", "hi", "hey"]:
            print("Bot : Hello! Nice to meet you. 😊")

        elif user == "how are you":
            print("Bot : I'm doing great! Thanks for asking. 😄")

        elif user == "what is your name":
            print("Bot : I am a Basic Python Chatbot.")

        elif user == "who created you":
            print("Bot : I was developed by VENKAT THOSHISH KRISHNA.")

        elif user == "what can you do":
            print("Bot : I can answer simple predefined questions.")

        elif user == "python":
            print("Bot : Python is a powerful and beginner-friendly programming language.")

        elif user == "thank you":
            print("Bot : You're welcome! 😊")

        elif user in ["bye", "exit", "quit"]:
            print("Bot : Goodbye! Have a wonderful day. 👋")
            break

        else:
            print("Bot : Sorry, I don't understand that yet.")


# ------------------------------------------------------------
# Program Entry
# ------------------------------------------------------------

if __name__ == "__main__":
    chatbot()