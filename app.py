import os
import streamlit as st
import markdown as md
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from PyPDF2 import PdfReader
from docx import Document

load_dotenv()
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')

def init():
  st.set_page_config(page_title="cup-of-tea", page_icon="🍵", layout="wide")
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
  h1 { font-size: 2rem !important; }
  h2, h3 { font-size: 1.2rem !important; }
  [data-testid="stHeader"] { height: 0rem; }
  .block-container { padding-top: 2rem !important; padding-bottom: 2rem !important; }
  [data-testid="stFileUploader"] { width: 100% !important; }
  [data-testid="stFileUploaderDropzone"] { padding: 0.5rem 1rem !important; min-height: unset !important; }
  [data-testid="stFileUploaderDropzone"] button { padding: 0rem 0.75rem !important; font-size: 0.85rem !important; }
  [data-testid="stFileUploaderDropzoneInstructions"] { font-size: 0.85rem !important; }
  [data-testid="stElementContainer"]:has(.floating-icon) { margin-bottom: -20px; }
  </style>
  </style>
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
    if GEMINI_API_KEY:
      try:
        st.session_state["llm"] = ChatGoogleGenerativeAI(model="gemini-3.5-flash", api_key=GEMINI_API_KEY)
      except Exception as e:
        st.sidebar.error(f"Failed to initialize ChatGoogleGenerativeAI: {e}")
    else:
      st.session_state["llm"] = None
      st.sidebar.markdown('*Note:* **GEMINI API key not found** in .env.')
  return st.session_state["llm"]

def get_chat_history(mode_key):
  key = f"chat_history_{mode_key}"
  if key not in st.session_state:
    st.session_state[key] = []
  return st.session_state[key]

def render_chat_history(chat_history):
  with st.container(height=300):
    for msg in chat_history:
      if isinstance(msg, SystemMessage):
        continue
      isUser = isinstance(msg, HumanMessage)
      role = "user" if isUser else "assistant"
      with st.chat_message(role):
        st.markdown(msg.text)

def mode_logic():
  mode = st.sidebar.radio("Choose a mode", ["📄 Review resume", "👥 Future consultation", "💬 Let's have a chat"])
  if mode == "📄 Review resume":
    st.subheader("✍️ Upload Resume")
    history_placeholder = st.empty()
    with history_placeholder.container():
      render_chat_history(get_chat_history("resume"))
    with st.form(key="resume_form", clear_on_submit=True):
      uploaded_file = st.file_uploader("Upload your Resume in PDF or Word", type=["pdf", "docx"])
      user_input = st.text_area("Describe your career goals, concerns, or experiences. I can also help you to prepare for interviews.")
      submitted = st.form_submit_button("🔍 Analyze Resume")
    if submitted:
      if uploaded_file is None and "resume_text" not in st.session_state:
        st.warning("Resume cannot be empty. How can I help you review it if I don't have it? 😞")
      else:
        chat_history = get_chat_history("resume")
        llm = load_llm()
        if not chat_history:
          chat_history.append(SystemMessage(content="You are a professional resume reviewer. Provide feedback on structure, language, and content. Do not save any of the information from the resume."))
        resume_text = ""
        display_msg = ""
        if uploaded_file is not None:
          display_msg = f"Sent *{uploaded_file.name}*"
          if uploaded_file.name.endswith(".pdf"):
            pdf_reader = PdfReader(uploaded_file)
            for page in pdf_reader.pages:
              resume_text += page.extract_text()
          elif uploaded_file.name.endswith(".docx"):
            doc = Document(uploaded_file)
            for para in doc.paragraphs:
              resume_text += para.text + "\n"
        if resume_text.strip():
          st.session_state["resume_text"] = resume_text
        text = st.session_state.get("resume_text", "")
        if user_input.strip():
          text += f"\n\nAdditional context from user: {user_input}"
          display_msg += f"\n\n{user_input}"
        llm_messages = chat_history + [HumanMessage(content=text)]
        chat_history.append(HumanMessage(content=display_msg))
        with history_placeholder.container():
          render_chat_history(chat_history)
          with st.spinner("Thinking..."):
            response = llm.invoke(llm_messages)
        chat_history.append(response)
      with history_placeholder.container():
        render_chat_history(get_chat_history("resume"))

  elif mode == "👥 Future consultation":
    st.subheader("🧭 Career Guidance")
    history_placeholder = st.empty()
    with history_placeholder.container():
      render_chat_history(get_chat_history("consultation"))
    with st.form(key="consultation_form", clear_on_submit=True):
      user_input = st.text_area("Describe your career goals, concerns, or experiences. I can also help you to prepare for interviews.")
      submitted = st.form_submit_button("💬 Get Advice")
    if submitted:
      if not user_input.strip():
        st.warning("Please provide some details about your situation.")
      else:
        chat_history = get_chat_history("consultation")
        llm = load_llm()
        if not chat_history:
          chat_history.append(SystemMessage(content="You are an experienced career counselor providing personalized advice on career development, job searching, interviews, skill building, and overcoming career challenges."))
        chat_history.append(HumanMessage(content=user_input))
        with history_placeholder.container():
          render_chat_history(chat_history)
          with st.spinner("Thinking..."):
            response = llm.invoke(chat_history)
        chat_history.append(response)
    with history_placeholder.container():
      render_chat_history(get_chat_history("consultation"))

  elif mode == "💬 Let's have a chat":
    st.subheader("🗣️ Casual Conversation")
    history_placeholder = st.empty()
    with history_placeholder.container():
      render_chat_history(get_chat_history("chat"))
    with st.form(key="chat_form", clear_on_submit=True):
      user_message = st.text_area("What's on your mind? Share anything you'd like to talk about.")
      submitted = st.form_submit_button("💬 Chat with AI")
    if submitted:
      if not user_message.strip():
        st.warning("Please enter a message to start the conversation.")
      else:
        chat_history = get_chat_history("chat")
        llm = load_llm()
        if not chat_history:
          chat_history.append(SystemMessage(content="You are a friendly conversational AI companion. Engage in natural, supportive conversations on any topic."))
        chat_history.append(HumanMessage(content=user_message))
        with history_placeholder.container():
          render_chat_history(chat_history)
          with st.spinner("Thinking..."):
            response = llm.invoke(chat_history)
        chat_history.append(response)
    with history_placeholder.container():
      render_chat_history(get_chat_history("chat"))

def main():
  init()
  mode_logic()
  st.markdown("""
  <p style="text-decoration: none;">⚠️ Please do not input any sensitive information here. Please <a href="https://ai.google.dev/gemini-api/terms" target="_blank" style="text-decoration: underline; color: white" >read this</a> before using this service.</p>
  """, unsafe_allow_html=True)
  
if __name__ == "__main__":
  main()