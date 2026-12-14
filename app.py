
import streamlit as st
from google import genai

# Page configuration
st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Gemini AI Assistant")
st.caption("Your personal AI assistant with conversational memory")

# Secure API key configuration
if "GOOGLE_API_KEY" not in st.secrets:
    st.error("Gemini API key is not configured.")
    st.stop()

client = genai.Client(
    api_key=st.secrets["GOOGLE_API_KEY"]
)

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear conversation
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Convert conversation into Gemini format
    conversation_history = []

    for message in st.session_state.messages:
        role = "user" if message["role"] == "user" else "model"

        conversation_history.append({
            "role": role,
            "parts": [{"text": message["content"]}]
        })

    try:
        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Gemini is thinking..."):

                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=conversation_history
                )

                answer = response.text

            st.markdown(answer)

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        st.error(f"Error generating response: {e}")
