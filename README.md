# 🤖 Gemini AI Chatbot

An AI-powered chatbot built using Python, Streamlit, and Google's Gemini API. The application provides an interactive web interface where users can ask questions and receive AI-generated responses.

## 🚀 Live Demo

**Try the application:** https://gemini-ai-chatbot-tzynusbgvwlnho8ymtq8ak.streamlit.app/

## ✨ Features

- Interactive chatbot interface
- Powered by Google Gemini
- Natural language question answering
- Real-time response generation
- Secure API key management using Streamlit Secrets
- Cloud deployment using Streamlit Community Cloud

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Streamlit | Web application framework |
| Google Gemini API | Generative AI model |
| Google Gen AI SDK | Gemini API integration |
| Streamlit Community Cloud | Application deployment |

## 🏗️ Application Architecture

User Input → Streamlit Interface → Google Gemini API → AI Response → User

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/pavankumarnambaru65-ux/gemini-ai-chatbot.git
```

### 2. Navigate to the project

```bash
cd gemini-ai-chatbot
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Key

Create `.streamlit/secrets.toml`:

```toml
GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY"
```

### 5. Run the application

```bash
streamlit run app.py
```

## 🔐 Security

The Gemini API key is stored securely using Streamlit Secrets and is not included in the public source code.

## 👨‍💻 Author

**Pavan Kumar**

GitHub: https://github.com/pavankumarnambaru65-ux

## ⭐ Support

If you find this project useful, consider giving the repository a star!
