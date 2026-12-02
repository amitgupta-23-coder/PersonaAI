# 🎬 CineSage – AI Movie Information Extractor

CineSage is an AI-powered movie information extraction application that uses Large Language Models (LLMs) to extract structured movie details from unstructured text.

Built using Python, LangChain, Groq, and Pydantic, it transforms ordinary movie descriptions into structured and organized information.

## 🚀 Features

- **Movie Information Extraction:** Extracts movie details from natural language paragraphs.
- **Structured Output:** Uses Pydantic to generate structured and validated data.
- **LLM Integration:** Uses Groq-hosted GPT-OSS-120B for intelligent information extraction.
- **Streamlit Interface:** Provides a simple and interactive web interface.
- **Optional Fields:** Handles missing information such as release year, director, and rating.
- **Genre and Cast Extraction:** Extracts multiple genres and cast members.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and prompt management |
| Groq | LLM inference provider |
| GPT-OSS-120B | Language model |
| Pydantic | Data validation and structured output |
| Streamlit | Web application interface |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
CineSage/
│
├── app.py
├── main.py
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd CineSage
```

### 3. Create a virtual environment

```bash
uv venv
```

Activate on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 6. Run the application

For the Streamlit interface:

```bash
streamlit run app.py
```

For the terminal version:

```bash
python main.py
```

## 🧠 How It Works

1. The user provides a paragraph containing movie information.
2. LangChain creates a prompt containing extraction instructions.
3. Pydantic generates the required output format instructions.
4. The Groq-hosted LLM processes the paragraph.
5. The model extracts movie information into structured fields.
6. PydanticOutputParser parses and validates the generated response.
7. The extracted movie information is displayed to the user.

## 📋 Extracted Information

The application extracts the following fields:

| Field | Description |
|---|---|
| Title | Movie name |
| Release Year | Year of release |
| Genre | Movie genres |
| Director | Movie director |
| Cast | Actors and actresses |
| Rating | Movie rating |
| Summary | Short movie summary |

## 🔮 Future Improvements

- Support multiple movie records from a single paragraph.
- Add movie poster integration.
- Store extracted movie information in a database.
- Export extracted information as JSON or CSV.
- Improve error handling and output validation.
- Add conversation-based movie search.

## 👨‍💻 Author

**Amit Gupta**

- GitHub: [@amitgupta-23-coder](https://github.com/amitgupta-23-coder)
- LinkedIn: [Amit Gupta](https://www.linkedin.com/in/amit-gupta-821202376/)

---

⭐ If you find this project interesting, consider giving it a star!

**Built with Python, LangChain, Groq & Pydantic.**