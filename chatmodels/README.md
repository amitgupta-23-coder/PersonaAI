# 🎭 AI Chatbot – Multiple Personality Modes

An interactive AI-powered chatbot built using **Python, LangChain, and Groq LLMs** that generates responses based on different personality modes.

Unlike a traditional chatbot, this application allows users to switch between different AI personalities, making conversations more engaging, expressive, and dynamic.

## 🚀 Features

- **😡 Angry Mode:** Generates responses with an angry, sarcastic, and aggressive personality.
- **😂 Funny Mode:** Responds with humor, jokes, and entertaining expressions.
- **😢 Sad Mode:** Generates emotional, melancholic, and sympathetic responses.
- **🔄 Dynamic Personality Switching:** Users can select their preferred personality mode.
- **⚡ LLM-Powered Responses:** Uses Groq-hosted language models through LangChain.
- **🔐 Environment Variable Support:** Securely manages API keys using dotenv.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and message management |
| Groq | LLM inference provider |
| GPT-OSS-120B | Language model |
| python-dotenv | Environment variable management |
| Streamlit | User interface (if using the Streamlit version) |

## 📂 Project Structure

```text
AI-Chatbot/
│
├── app.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd AI-Chatbot
```

### 3. Create a virtual environment

```bash
uv venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 6. Run the application

For a terminal-based version:

```bash
python app.py
```

For a Streamlit version:

```bash
streamlit run app.py
```

## 🧠 How It Works

1. The user selects a personality mode.
2. The application creates the appropriate system prompt.
3. The selected personality instructions are passed to the Groq language model through LangChain.
4. The user enters a message.
5. The LLM processes the message according to the selected personality.
6. The chatbot generates and displays the response.

## 🔮 Future Improvements

- Add more personality modes.
- Implement conversation memory.
- Build a modern Streamlit interface.
- Add chat history.
- Support real-time personality switching.
- Deploy the application online.

## 👨‍💻 Author

**Amit Gupta**

- GitHub: [@amitgupta-23-coder](https://github.com/amitgupta-23-coder)
- LinkedIn: [Amit Gupta](https://www.linkedin.com/in/amit-gupta-821202376/)

---

⭐ If you find this project interesting, consider giving it a star!

**Built with Python, LangChain & Groq.**