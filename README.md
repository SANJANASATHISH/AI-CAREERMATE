# 🚀 CareerMate AI – AI-Powered Placement Preparation Assistant

CareerMate AI is an AI-powered placement preparation assistant built using the Google Agents Development Kit (ADK) and the Google Gemini API. It helps students prepare for software engineering placements by providing structured study plans, resume reviews, and mock interview practice through an intelligent agent interface.

---

## 📌 Problem Statement

Preparing for software engineering placements involves multiple tasks such as learning Data Structures & Algorithms (DSA), creating an effective resume, and practicing technical interviews. Students often rely on different platforms and lack a single assistant that can guide them throughout the preparation process.

CareerMate AI addresses this by bringing these capabilities into one intelligent assistant.

---

## ## ✨ Features

### 📚 Study Planner
Generates a structured 30-day DSA preparation roadmap covering topics such as:

- Arrays & Strings
- Hashing
- Two Pointers
- Sliding Window
- Stack & Queue
- Linked Lists
- Binary Search
- Trees
- Graphs
- Dynamic Programming
- Revision

---

### 📄 Resume Reviewer

Reviews a student's resume and provides suggestions including:

- Strong action verbs
- Quantifying achievements
- Highlighting technical projects
- Mentioning technologies used
- Adding GitHub and LinkedIn profiles
- Keeping the resume concise

---

### 🎤 Interview Coach

Generates mock interview questions based on the selected topic and difficulty level.

Provides interview guidance including:

- Thought process explanation
- Brute-force to optimized solutions
- Time and space complexity discussion
- Clean coding practices

---

### 🧠 Interactive Mock Interview

Simulates an interview session by:

- Asking technical questions
- Accepting user answers
- Providing structured feedback
- Scoring responses
- Moving through multiple interview rounds
---

## 🏗️ System Architecture

```
                User
                  │
                  ▼
         CareerMate AI Agent
                  │
        Google Gemini API
                  │
     ┌──────────┼──────────┐
     ▼          ▼          ▼
Study Planner Resume Review Interview Coach
```

---

## 🛠️ Technologies Used

- Python
- Google Agents Development Kit (ADK)
- Google Gemini API
- FastAPI
- Git & GitHub

---

## 📂 Project Structure

```
careermate-ai/
│
├── app/
│   ├── agent.py
│   ├── fast_api_app.py
│   └── app_utils/
│
├── tests/
├── README.md
├── pyproject.toml
├── agents-cli-manifest.yaml
├── GEMINI.md
└── Dockerfile
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/SANJANASATHISH/AI-CAREERMATE.git
cd AI-CAREERMATE
```

Install dependencies:

```bash
agents-cli install
```

Configure your Google Gemini API key by creating a `.env` file:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

Run the application:

```bash
agents-cli playground
```

---

## 💡 Example Prompts

### Study Planner

```
Create a 30-day DSA study plan.
```

### Resume Review

```
Review my resume.

I am a Computer Science student.
I know Java and Python.
Built a Library Management System.
Solved 150 LeetCode problems.
```

### Interview Coach

```
Start a mock interview on Arrays.
```

---

## ⚠️ Note

This project uses the Google Gemini API. A valid API key is required to access AI features. Free-tier API usage is subject to Google's quota and rate limits.

---

## 🎯 Future Enhancements

- Voice-based interview practice
- ATS Resume Scoring
- Company-specific interview preparation
- Coding challenge evaluation
- Student progress dashboard

---

## 👩‍💻 Author

**Sanjana Sathish**

GitHub: https://github.com/SANJANASATHISH

---

## 📄 License

This project was developed for educational purposes and AI placement preparation.
