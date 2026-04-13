# 🚀 Python Mini Projects Collection

> ⚡ These are small Python tasks completed as part of the **CodeAlpha Internship**.

This repository contains **three Python-based mini projects** demonstrating automation, file handling, and basic user interaction.

---

# 📌 Projects Overview

## 1️⃣ Stock Portfolio Tracker

A simple command-line application that helps users calculate their total stock investment.

### ✨ Features:

* User inputs stock names and quantities
* Uses predefined stock prices (AAPL, TSLA, GOOG, MSFT)
* Calculates total investment value
* Displays portfolio summary
* Saves results to `portfolio.txt`

### 🧠 Concepts Used:

* Dictionary (for stock prices)
* Loops and conditions
* User input/output
* File handling

### ▶️ How It Works:

1. User enters stock names
2. Inputs quantity
3. Program calculates investment per stock
4. Displays total
5. Saves result in a file

---

## 2️⃣ Task Automation Script (Menu-Based)

A menu-driven Python tool that automates common repetitive tasks.

### ✨ Features:

#### 📁 Move JPG Files

* Moves all `.jpg` files from source folder to destination folder

#### 📧 Extract Emails

* Extracts email addresses from a `.txt` file using regex
* Saves extracted emails to another file

#### 🌐 Scrape Website Title

* Fetches and displays the title of a given website

### 🧠 Concepts Used:

* `os` → file and directory handling
* `shutil` → moving files
* `re` → regular expressions
* `requests` → sending HTTP requests
* `BeautifulSoup` → parsing HTML

### ▶️ How It Works:

1. User selects an option from menu
2. Corresponding function runs
3. Output is displayed

---

## 3️⃣ Basic Chatbot

A simple rule-based chatbot built using Python.

### ✨ Features:

* Responds to inputs like:

  * "hello"
  * "how are you"
  * "bye"
* Runs continuously until user exits

### 🧠 Concepts Used:

* if-elif conditions
* Functions
* Loops
* String handling

### ▶️ How It Works:

1. User enters a message
2. Input is matched with predefined conditions
3. Chatbot responds accordingly
4. Loop continues until "bye"

---

# 🏗️ Project Structure

```
├── stock_tracker.py      # Stock Portfolio Tracker
├── automation.py         # Task Automation Script
├── chatbot.py            # Basic Chatbot
├── portfolio.txt         # Generated output file
├── README.md             # Documentation
```

---

# ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd <repo-folder>
```

### 2. Install dependencies

```bash
pip install requests beautifulsoup4
```

---

# ▶️ How to Run

### Run Stock Tracker

```bash
python stock_tracker.py
```

### Run Automation Tool

```bash
python automation.py
```

### Run Chatbot

```bash
python chatbot.py
```

---

# 💡 Key Learnings

* Automation using Python
* File handling and data processing
* Regular expressions (regex)
* Web scraping basics
* Building interactive CLI programs

---

# 🚀 Future Improvements

* Add GUI using Tkinter
* Improve chatbot intelligence
* Use real-time stock APIs
* Support more file formats in automation

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
