# 🤖 AI Hybrid ChatGPT Chatbot

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-API-green.svg)
![Status](https://img.shields.io/badge/Status-Completed-success.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

# 📌 Project Overview

The **AI Hybrid ChatGPT Chatbot** is a Python-based intelligent chatbot developed as part of the **CodeAlpha Python Programming Internship – Task 4**.

This project combines:

- Traditional **rule-based chatbot logic**
- Modern **Artificial Intelligence using OpenAI ChatGPT API**

The chatbot first checks user messages against predefined responses. If the query is not recognized, it automatically uses the ChatGPT API to generate an intelligent response.

This creates a simple yet powerful conversational AI experience.

---

# 🎯 Objective

The objective of this project is to build a chatbot that:

- Accepts user input through the console
- Provides predefined responses for common conversations
- Uses OpenAI ChatGPT API for advanced queries
- Maintains conversation context
- Saves chat history automatically

---

# ✨ Features

## 🤖 Hybrid Intelligence

- Rule-based responses using Python
- ChatGPT API integration for complex questions


## 💬 Interactive Conversation

- Real-time user interaction
- Continuous conversation loop
- Natural language support


## 🧠 AI Capabilities

- Answers general questions
- Explains technical concepts
- Provides educational assistance
- Generates intelligent responses


## 🔐 Secure API Handling

- API key stored safely using `.env`
- Prevents accidental exposure of credentials


## 📝 Chat History

- Automatically stores conversations
- Saves timestamp, user messages, and AI responses


## ⚡ Additional Commands

The chatbot supports:

```
hello
hi
how are you
your name
developer
github
time
date
bye
exit
quit
```

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Core programming language |
| OpenAI API | AI response generation |
| python-dotenv | Secure environment variables |
| File Handling | Chat history storage |
| Functions | Program modularity |
| Conditional Logic | Rule-based responses |

---

# 📂 Project Structure

```
AI_Hybrid_Chatbot/

│
├── main.py
│
├── README.md
│
├── LICENSE
│
├── requirements.txt
│
├── .env.example
│
├── .gitignore
│
└── chat_history.txt
```

---

# 🚀 Installation & Setup

## Step 1: Clone Repository

```bash
git clone https://github.com/your-username/AI_Hybrid_Chatbot.git
```

Navigate into the project:

```bash
cd AI_Hybrid_Chatbot
```

---

## Step 2: Install Dependencies

Install required Python packages:

```bash
pip install -r requirements.txt
```

or:

```bash
pip install openai python-dotenv
```

---

## Step 3: Configure OpenAI API Key

Create a new file:

```
.env
```

Add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

Example:

```
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxx
```

⚠️ Never upload your `.env` file to GitHub.

---

## Step 4: Run the Application

Execute:

```bash
python main.py
```

---

# 💻 Sample Output

```
============================================================
            🤖 AI HYBRID CHATGPT CHATBOT
============================================================


You : hello

Bot : Hi! Nice to meet you 😊


You : how are you

Bot : I'm fine, thanks! How can I help you?


You : explain artificial intelligence

Bot :

Artificial Intelligence is a field of computer science
that enables machines to simulate human intelligence.


You : bye

Bot : Goodbye! 👋
```

---

# 🧩 Working Architecture

```
                 USER INPUT
                     |
                     ↓
              Python Chatbot
                     |
        ----------------------------
        |                          |
        ↓                          ↓
 Rule-Based Response        ChatGPT API
        |                          |
        ----------------------------
                     |
                     ↓
              Final Response
                     |
                     ↓
             Save Chat History
```

---

# 📚 Concepts Implemented

## Python Concepts

- Variables
- Functions
- Loops
- Conditional Statements
- String Handling
- Exception Handling


## Advanced Concepts

- API Integration
- Environment Variables
- File Handling
- AI Model Communication

---

# 🎓 Internship Details

**Program:**
CodeAlpha Python Programming Internship

**Task:**
Task 4 – Basic Chatbot

**Project Type:**
AI Powered Hybrid Chatbot

---

# 👨‍💻 Developer

**VENKAT THOSHISH KRISHNA**

B.Tech Computer Science & Engineering

Aditya College of Engineering, Madanapalle

GitHub:

https://github.com/thoshishkrishna2007-ind

---

# 🔮 Future Enhancements

Possible improvements:

- Voice-based conversation
- GUI interface using Tkinter
- Web application deployment
- User authentication
- Database storage
- Multi-language support
- Speech recognition
- AI memory system

---

# ⭐ Contribution

Contributions, suggestions, and improvements are welcome.

If you like this project, consider giving it a ⭐ on GitHub.

---

# 📄 License

This project is licensed under the MIT License.
