# 🍵 cup-of-tea
A conversational AI companion app.
Built with **Streamlit** (Python) and powered by **Google Gemini** via **LangChain**.  
🔗 **Live Demo:** https://cup-of-tea.streamlit.app/  
Developed on **Streamlit** with AI-generated answers powered by **Google Gemini** (via LangChain).

# Project Overview
## App (Streamlit)
- Single-page UI with sidebar mode switcher
- Session-state chat history per mode
- PDF parsing for resume uploads (PyPDF2)
- LLM calls via `langchain-google-genai` (Gemini 3.5 Flash)
- Custom CSS animations (floating icons, tooltip)
## Modes
- **📄 Review resume**: upload a PDF or Word (.docx) resume, get structured feedback on structure, language, and content
- **👥 Future consultation**: describe career goals or interview prep needs, get personalized guidance
- **💬 Let's have a chat**: open-ended conversation with a friendly AI companion
## Structure
```
cup-of-tea/
├── app.py               # Streamlit application (all app code)
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (not committed)
├── .env.example         # Template for .env
└── .gitignore
```

# 🚀 Quick Start Guide
Open Command Prompt
## Step 1: Install Dependencies
```
pip install -r requirements.txt
```
## Step 2: Set Up Environment Variables
Copy `.env.example` to `.env` and fill in the values.

# Start The App
```
python -m streamlit run app.py
```

# 🎮 Test the App
1. **Pick a mode** from the sidebar: Review resume, Future consultation, or Let's have a chat
2. **Review resume**: upload a PDF, click "🔍 Analyze Resume", read the AI suggestions
3. **Future consultation**: describe your goals in the text area, click "💬 Get Advice"
4. **Casual chat**: type a message, click "💬 Chat with AI", continue the conversation