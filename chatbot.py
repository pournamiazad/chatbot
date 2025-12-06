from dotenv import load_dotenv

load_dotenv()

import os

key = os.getenv("GROQ_API_KEY")

import streamlit as st
from groq import Groq

# 1. Initialize Groq client
client = Groq(api_key=key)

system_prompt = """You are a helpful AI assistant that helps users with cooking."""

# 2. Set up Streamlit app
st.set_page_config(page_title="Groq AI ChatBot", page_icon="🤖", layout="wide")
st.title("🤖 Groq AI ChatBot with Streamlit")

st.sidebar.title("Configuration")
st.sidebar.write("Select the model to use for the chatbot:")
model_option = st.sidebar.selectbox(
    "Choose a Groq model", ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"]
)
st.sidebar.write(f"Using model: {model_option}")

# 3. Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": system_prompt}]

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 4. Handle user input
if prompt := st.chat_input("Type your message here..."):
    st.session_state.messages.append({"role": "user", "content": str(prompt)})
    with st.chat_message("user"):
        st.markdown(prompt)

    api_messages = [
        {"role": m["role"], "content": m["content"]} for m in st.session_state.messages
    ]
    # st.write(f"Sending to Groq API: {api_messages}")

    chat_completion = client.chat.completions.create(
        model=model_option,
        messages=api_messages,
        stream=True,
    )

    full_response = ""
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        for chunk in chat_completion:
            chunk_message = chunk.choices[0].delta.content
            if isinstance(chunk_message, str):
                full_response += chunk_message
                response_placeholder.markdown(full_response + "▌")
        response_placeholder.markdown(full_response)
    st.session_state.messages.append({"role": "assistant", "content": full_response})
