
import streamlit as st
from google import genai

st.set_page_config(
    page_title="Gemini AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Gemini AI Assistant")
st.write("Ask me anything!")

# Secure API key configuration
if "GOOGLE_API_KEY" not in st.secrets:
    st.error("Gemini API key is not configured.")
    st.stop()

client = genai.Client(
    api_key=st.secrets["GOOGLE_API_KEY"]
)

user_input = st.text_input("Ask anything")

if st.button("Enter"):
    if user_input:
        try:
            with st.spinner("Generating response..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=user_input
                )

            st.write(response.text)

        except Exception as e:
            st.error(f"Error generating response: {e}")
