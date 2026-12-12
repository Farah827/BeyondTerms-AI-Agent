# 🔎 BeyondTerms


**BeyondTerms** is an AI-powered document analysis agent designed to help users understand contracts and lengthy documents through natural-language questions and evidence-based answers.

## 🎯 The Problem

Contracts often contain complex language and important details that are difficult to locate and understand. Manually reviewing lengthy documents can be time-consuming.

BeyondTerms simplifies document review by retrieving relevant information and presenting clear answers supported by evidence from the uploaded document.

## ✨ Key Features

| Feature                    | Description                                           |
| :------------------------- | :---------------------------------------------------- |
| 📄 **Document Upload**     | Upload PDF and TXT documents.                         |
| 💬 **Question Answering**  | Ask questions in natural language.                    |
| 🔍 **Evidence Retrieval**  | Retrieve relevant passages from the document.         |
| 🧠 **AI Agent**            | Dynamically selects the appropriate document tool.    |
| 📝 **Document Summary**    | Access document content for broader analysis.         |
| 🔄 **Follow-up Questions** | Continue the investigation with conversation context. |

## ⚙️ How It Works

1. The user uploads a PDF or TXT document.
2. The document text is extracted and divided into smaller chunks.
3. The AI agent interprets the question and selects the appropriate tool.
4. Relevant passages are retrieved using BM25-based search.
5. The agent uses the retrieved evidence to generate an answer.
6. The answer is presented with supporting document evidence.

## 🏗️ Architecture

```text
                    USER
                      |
                      v
                STREAMLIT UI
                      |
                      v
                   AI AGENT
                      |
                TOOL SELECTION
                      |
              +-------+-------+
              |               |
              v               v
        SEARCH DOCUMENT   GET SUMMARY
              |               |
              v               v
          BM25 SEARCH    TEXT EXTRACTION
              |               |
              +-------+-------+
                      |
                      v
              DOCUMENT EVIDENCE
                      |
                      v
               FINAL RESPONSE
                      |
                      v
                    USER
```

## 🛠️ Technology Stack

<p>
  <img src="https://img.shields.io/badge/Python-8B7355?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-26364A?style=flat-square&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/BM25-9B8065?style=flat-square" />
  <img src="https://img.shields.io/badge/PyMuPDF-C8B89A?style=flat-square" />
  <img src="https://img.shields.io/badge/LLM-6B788A?style=flat-square" />
</p>
- **Python** — Core application logic.
- **Streamlit** — User interface.
- **Large Language Model API** — Agent reasoning and response generation.
- **BM25** — Document retrieval.
- **PyMuPDF** — PDF text extraction.

## 📁 Project Structure

```text
BeyondTerms/
│
├── agent/
│   ├── core.py
│   └── tools.py
│
├── document/
│   └── retriever.py
│
├── ui/
│   ├── components.py
│   ├── layout.py
│   └── styles.py
│
├── assets/
│   └── detective_sidebar.png
│
├── samples/
├── tests/
├── app.py
├── requirements.txt
└── README.md
```

## 🚀 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Farah827/BeyondTerms-AI-Agent.git
cd BeyondTerms-AI-Agent
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Configure the API key required by the application as an environment variable before running the project.

### 5. Run BeyondTerms

```bash
streamlit run app.py
```

## 🧪 Testing

Run the automated tests using:

```bash
pytest -q
```

Manual testing covers document-related questions, follow-up questions, missing information, and questions unrelated to the uploaded document.

## 💡 Key Design Decisions

- **Tool-Based Architecture:** The LLM decides which document tool to use instead of relying on predefined questions and answers.
- **BM25 Retrieval:** Retrieves relevant passages from lengthy documents.
- **Evidence-Grounded Responses:** Answers are generated using retrieved document content to reduce unsupported assumptions.

## ⚠️ Limitations

- Answer quality depends on the quality and readability of the uploaded document.
- Scanned PDFs may require OCR before text can be retrieved.
- BeyondTerms does not replace professional legal advice.
- Responses are limited to the uploaded document and the capabilities of the configured AI model and tools.

## 🖥️ Screenshots

### Application Interface

<img width="1162" height="657" alt="Screenshot 2026-12-12 at 3 39 53 PM" src="https://github.com/user-attachments/assets/52a99dac-056d-47a0-97bb-b5fa4c19e6a2" />


### Document Investigation

<img width="1162" height="657" alt="Screenshot 2026-12-12 at 3 39 06 PM" src="https://github.com/user-attachments/assets/c5269986-b3c3-4424-b966-bdff59e4f1d0" />


---

<p align="center">
&#x20; \<strong>BEYONDTERMS\</strong>\<br />
&#x20; \<em>Understand Beyond the Fine Print.\</em>\<br />
&#x20; 🔎
</p>

