import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from PyPDF2 import PdfReader

def init():
  load_dotenv()
  os.environ["GOOGLE_API_KEY"] = "your_google_api_key"

  st.set_page_config(page_title="cup-of-tea", page_icon="🍵", layout="centered")
  st.title("🍵 cup-of-tea | why don't you chill a bit?")

  st.markdown("""
  <style>
  .floating-icon {
    position: absolute;
    font-size: 2em;
    animation: float 6s ease-in-out infinite;
    opacity: 0.5;
  }
  .floating-icon:nth-child(1) { top: 10%; left: 10%; animation-delay: 0s; }
  .floating-icon:nth-child(2) { top: 20%; right: 10%; animation-delay: 1s; }
  .floating-icon:nth-child(3) { top: 40%; left: 20%; animation-delay: 2s; }
  .floating-icon:nth-child(4) { top: 60%; right: 20%; animation-delay: 3s; }
  .floating-icon:nth-child(5) { top: 80%; left: 30%; animation-delay: 4s; }
  .floating-icon:nth-child(6) { top: 30%; right: 30%; animation-delay: 5s; }
  @keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-20px); }
  }
  .tooltip {
    position: fixed;
    right: 10px;
    bottom: 10px;
    transform: translateY(-50%);
    font-size: 2em;
    display: inline-block;
  }
  .tooltiptext {
    font-size: 0.75em;
  }
  .tooltip .tooltiptext {
    visibility: hidden;
    width: 100px;
    background-color: black;
    color: #fff;
    text-align: center;
    border-radius: 6px;
    border: 1px solid white;
    padding: 5px 0;
    position: absolute;
    z-index: 1;
    bottom: 100%;
    left: -5px;
    margin-left: -60px;
  }
  .tooltip:hover .tooltiptext {
    visibility: visible;
  }
  </style>
  <div class="floating-icon">✨</div>
  <div class="floating-icon">🌈</div>
  <div class="floating-icon">💎</div>
  <div class="floating-icon">🍒</div>
  <div class="floating-icon">🧸</div>
  <div class="floating-icon">🪄</div>
  <div class="tooltip">
  <a href="https://en.wikipedia.org/wiki/Tea" target="_blank" style="text-decoration: none;">🍵</a>
  <span class="tooltiptext">Click for surprise</span>
  </div>
  """, unsafe_allow_html=True)

def load_llm():
  if "llm" not in st.session_state:
    st.session_state["llm"] = ChatGoogleGenerativeAI(model="gemini-2.5-pro")
  return st.session_state["llm"]

def get_chat_history():
  if "chat_history" not in st.session_state:
    st.session_state["chat_history"] = []
  return st.session_state["chat_history"]

def mode_logic():
  mode = st.sidebar.radio("Choose a mode", ["📄 Review resume", "👥 Future consultation", "💬 Let's have a chat"])

  if mode == "📄 Review resume":
    st.subheader("✍️ Upload Resume")
    uploaded_file = st.file_uploader("Upload your Resume in PDF", type=["pdf"])
    if st.button("🔍 Analyze Resume"):
      if uploaded_file is None:
        st.warning("Resume cannot be empty. How can I help you review it if I don't have it? 😞")
      else:
        chat_history = get_chat_history()
        llm = load_llm()
        chat_history.clear()
        chat_history.append(SystemMessage(content="You are a professional resume reviewer. Provide feedback on structure, language, and content."))

        pdf_reader = PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
          text += page.extract_text()
        chat_history.append(HumanMessage(content=text))

        response = llm.invoke(chat_history)
        chat_history.append(response)

        st.markdown("### 💬 AI Suggestions:")
        st.write(response.content)

  elif mode == "👥 Future consultation":
    st.subheader("🧭 Career Guidance")
    user_input = st.text_area("Describe your career goals, concerns, or experiences. I can also help you to prepare for interviews.")
    if st.button("💬 Get Advice"):
      if not user_input.strip():
        st.warning("Please provide some details about your situation.")
      else:
        chat_history = get_chat_history()
        llm = load_llm()
        chat_history.clear()
        chat_history.append(SystemMessage(content="You are an experienced career counselor providing personalized advice on career development, job searching, interviews, skill building, and overcoming career challenges."))
        chat_history.append(HumanMessage(content=user_input))

        response = llm.invoke(chat_history)
        chat_history.append(response)

        st.markdown("### 💬 Career Advice:")
        st.write(response.content)

  elif mode == "💬 Let's have a chat":
    st.subheader("🗣️ Casual Conversation")
    user_message = st.text_area("What's on your mind? Share anything you'd like to talk about.")

    if st.button("💬 Chat with AI"):
      if not user_message.strip():
        st.warning("Please enter a message to start the conversation.")
      else:
        chat_history = get_chat_history()
        llm = load_llm()
        chat_history.append(SystemMessage(content="You are a friendly conversational AI companion. Engage in natural, supportive conversations on any topic."))
        chat_history.append(HumanMessage(content=user_message))

        response = llm.invoke(chat_history)
        chat_history.append(response)

        st.markdown("### 💬 AI Response:")
        st.write(response.content)

def main():
  init()
  mode_logic()
  st.markdown("""
  <hr>
  <p style="text-decoration: none;">⚠️ Please do not input any sensitive information here. Please <a href="https://ai.google.dev/gemini-api/terms" target="_blank" style="text-decoration: underline; color: white" >read this</a> before using this service.</p>
  """, unsafe_allow_html=True)
  
if __name__ == "__main__":
  main()