# Personal Python Question-Answering Chatbot

A retrieval-based chatbot that answers Python programming questions from a predefined knowledge base. The Streamlit interface accepts natural-language questions and displays the closest matching answer.

## Features

- **Interactive chat interface:** Ask Python-related questions in a polished, responsive Streamlit chat app.
- **Predefined knowledge base:** 30 Python Q&A entries in `knowledge_base.json`.
- **Natural language processing:** TF-IDF vectorization represents questions and keywords numerically.
- **Similarity matching:** Cosine similarity finds the closest knowledge-base entry.
- **Fallback handling:** Low-scoring, unrelated questions receive a fallback response.
- **Ambiguity handling:** The chatbot asks for clarification when the top matches are too close.
- **Suggested prompts:** Start with one-click sample questions.
- **Chat history and End chat:** Keeps messages during the Streamlit session and provides a button to end the current conversation.

## Tech stack

| Technology | Purpose |
| --- | --- |
| Python | Core programming language |
| Streamlit | Chat interface |
| Scikit-learn | TF-IDF vectorization and cosine similarity |
| JSON | Predefined Python Q&A knowledge base |

## How it works

1. `chatbot.py` loads questions, keywords, and answers from `knowledge_base.json`.
2. Scikit-learn's `TfidfVectorizer` converts each saved question and its keywords into a numerical vector.
3. A user's question is converted with the same vectorizer.
4. Cosine similarity scores the question against all knowledge-base entries.
5. The closest entry is selected. The chatbot returns a fallback if the best score is below `0.30`, or asks the user to rephrase if the top two scores differ by less than `0.05`.
6. The matching answer is shown in the Streamlit chat interface.

This is information retrieval from a fixed knowledge base. It does not generate new answers, execute Python code, or know topics that are not represented in the JSON file.

## Project structure

```text
Python_QA_Chatbot/
├── app.py                 # Streamlit interface and session chat history
├── chatbot.py             # Knowledge-base loading and NLP matching
├── knowledge_base.json    # 30 predefined Python Q&A entries
├── requirements.txt       # Python dependencies
├── .gitignore             # Excludes local environment and cache files
├── README.md              # Project documentation
└── venv/                  # Local virtual environment; do not include in source control
```

## Installation and setup

### Prerequisites

- Python 3.10 or newer
- Git (only needed to clone the repository)

### Clone the repository

Replace `<YOUR_GITHUB_REPOSITORY_URL>` with the repository URL, then run:

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Python_QA_Chatbot
```

If you already have the project folder, open a terminal in that folder and skip cloning.

### Create and activate a virtual environment

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Windows Command Prompt:

```cmd
venv\Scripts\activate
```

### Install dependencies and run

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit prints a local address, usually `http://localhost:8501`, and normally opens it in your browser.

## Example questions

- What is Python?
- What are packages in Python?
- What is the difference between a list and a tuple?
- Explain inheritance in Python.
- What are lambda functions?
- What is exception handling?
- What is a decorator in Python?

Questions outside the covered knowledge base receive a fallback response. Similarity scores are matching signals, not calibrated measures of answer correctness.

## Dependencies

The project uses `streamlit` for the web interface and `scikit-learn` for text vectorization and similarity matching. Install both with:

```bash
python -m pip install -r requirements.txt
```

## Limitations

Answers are limited to the 30 entries in the knowledge base. TF-IDF matching is based on shared words and phrases, so it can miss paraphrases or return a related but incorrect answer. Review and expand the knowledge base to improve coverage.
