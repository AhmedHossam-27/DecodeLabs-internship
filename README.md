# Project 1: Rule-Based AI Chatbot 🤖

Welcome to the foundational phase of your Artificial Intelligence track at **DecodeLabs** (Batch 2026). This project establishes a strict **Deterministic (White Box)** system utilizing control flow and logic, achieving a 100% zero-hallucination guardrail architecture before moving into machine learning.

---

## 📌 Project Architecture
The system purely implements the **IPO Blueprint** (Input - Process - Output) inside a continuous digital loop:

1. **Input & Sanitization:** Captures user prompt, strips trailing whitespaces, and converts text to lowercase to prevent syntactic runtime errors.
2. **Process (Intent Matching):** Evaluates clean inputs through strict programmatic decision-making conditions (`if-elif-else`).
3. **Output:** Delivers immediate, hardcoded logic path responses or gracefully terminates the runtime environment upon receiving exit commands.

---

## 🛠️ System Requirements
* **Python 3.x** installed on your local machine.
* An IDE/Code Editor (Recommended: **VS Code**).

---

## 🚀 Execution Steps in VS Code

1. **Create File:** Open your project folder in VS Code and create a file named `chatbot.py`.
2. **Paste Code:** Copy and paste the core Python implementation code (provided below) into the file.
3. **Open Terminal:** Launch the integrated terminal in VS Code using the shortcut (`Ctrl + ~`) or via the top menu (`Terminal -> New Terminal`).
4. **Run Program:** Execute the file by running the following command:
```bash
   python chatbot.py
