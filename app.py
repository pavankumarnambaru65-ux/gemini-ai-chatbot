import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load API Key
load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

# Load Gemini Model
model = genai.GenerativeModel("gemini-3.5-flash")

# UI
st.title("🤖 Gemini AI Assistant")

user_input = st.text_input("Ask anything")

if st.button("Enter"):

    if user_input:

        response = model.generate_content(user_input)

        st.write(response.text)
