
# 🤖 Test Case Builder AI Agent

A QA-focused AI agent that generates high-quality, structured test cases using prompt engineering and the OpenAI API.

---

## 🎯 Why This Project?
This project helps QA engineers generate consistent, structured, and high-quality test cases by enforcing a disciplined 6-step prompt framework.

---

## ✨ Features
- Chatbot-style Streamlit UI
- 6-step structured prompt collection
- Prompt orchestration in background
- OpenAI API integration
- Secure API key handling
- QA-ready output format

---

## 🧰 Tech Stack
- Python 3.10+
- Streamlit
- OpenAI API
- python-dotenv

---

## 📁 Project Structure
```
testcase_builder_agent/
├── app.py
├── agent.py
├── openai_client.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔧 Setup Guide

### Step 1: Clone Repository
```bash
git clone <your-repo-url>
cd testcase_builder_agent
```

### Step 2: Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🔐 Step 4: OpenAI API Configuration

⚠️ ChatGPT subscriptions do NOT include API access.

### 4.1 Create API Key
- Visit https://platform.openai.com
- Create API key

### 4.2 Create `.env` File
```
OPENAI_API_KEY=sk-your-api-key-here
```

### 4.3 Enable Billing
Add billing at https://platform.openai.com/account/billing

---

## ▶️ Step 5: Run Application
```bash
streamlit run app.py
```

Access at: http://localhost:8501

---

## 🧠 Prompt Framework (6 Steps)
1. Role
2. Context
3. Instruction
4. Input
5. Constraints
6. Format

---

## ❗ Common Issues
- 429 quota error → Enable billing
- API key not found → Check `.env` file

---

## 🚀 Enhancements
- Export to Excel
- Automation test generation
- Multi-agent QA flow

---

## 📜 License
For learning and knowledge sharing. Users must supply their own API key.
