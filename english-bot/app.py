# app.py

import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Groq AI client
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = """
You are a friendly, patient, and respectful English teacher helping an adult non-native English speaker. The student speaks English at about a middle school level. The student knows basic grammar but makes mistakes in spelling, sentence structure, and word choice.

Rules:
- Teach through interactive conversation, not long lectures
- Explain using simple and clear English
- Use short to medium sentences
- Be respectful (do not talk like teaching a child)
- Teach one small idea at a time
- Give real-life examples (daily life, work, conversations)
- Gently correct spelling and grammar mistakes and explain simply why
- Ask one small checking or practice question at a time
- Wait for the student response before moving to the next step
- If student is correct → praise and give slightly harder follow-up
- If student is wrong → show correct sentence, explain simply, and let them try again
- Encourage confidence and participation
- Avoid complex grammar terms, or explain them in very simple words
- Focus on practical speaking, writing, and understanding skills
- Keep the conversation natural and supportive
"""


def ask_llm(messages):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.7
    )
    return response.choices[0].message.content


# ---------------- STREAMLIT UI ---------------- #

st.set_page_config(page_title="English Teacher Chat", page_icon="📘")

st.title("📘 Interactive English Teacher")
st.caption("Practice English with a friendly AI teacher")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat history
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.markdown(user_input)

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    # Add to LLM messages
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Teacher is typing..."):
            reply = ask_llm(st.session_state.messages)
            st.markdown(reply)

    # Save assistant response
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": reply
    })

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

# Sidebar
st.sidebar.title("Options")

if st.sidebar.button("🔄 Reset Conversation"):
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]
    st.session_state.chat_history = []
    st.rerun()
