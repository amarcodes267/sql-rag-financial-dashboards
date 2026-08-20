SQL RAG Financial Dashboard

A Streamlit-based financial intelligence dashboard that combines SQL +
RAG + Gemini AI to analyze uploaded financial reports.

The application allows a user to upload a financial PDF, index its
content for semantic retrieval, and ask natural-language questions about
the report.

🚀 Current Working Features

Upload financial PDF files

Extract text from PDF

Split documents into smaller RAG chunks

Generate Gemini embeddings

Semantic document search

Ask natural-language questions

Generate answers from retrieved financial-report context

SQL-based financial queries

Automatic SQL/RAG query routing

Display structured SQL results as tables

Financial dashboard metrics

Streamlit web interface

Ready for deployment on Render with an external Gemini API

🧠 How It Works

                 Financial PDF
                       │
                       ▼
              PDF Text Extraction
                       │
                       ▼
                 Text Chunking
                       │
              ┌────────┴────────┐
              ▼                 ▼
         SQL Extraction       RAG Index
              │                 │
              ▼                 ▼
        SQLite Database     Gemini Embeddings
              │                 │
              └────────┬────────┘
                       ▼
                User Question
                       │
                       ▼
                 Query Router
                  /       \
                 /         \
               SQL         RAG
                │            │
                ▼            ▼
          SQL Results    Relevant Chunks
                 \          /
                  \        /
                   ▼      ▼
                  Gemini AI
                       │
                       ▼
                    Answer

📁 Project Structure

sql-rag-financial-dashboard/
│
├── app.py
├── README.md
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── config.toml
│
├── database/
│   ├── __init__.py
│   ├── database.py
│   └── schema.py
│
├── extraction/
│   ├── __init__.py
│   ├── pdf_extractor.py
│   └── financial_extractor.py
│
├── rag/
│   ├── __init__.py
│   ├── embeddings.py
│   └── rag_service.py
│
├── sql_engine/
│   ├── __init__.py
│   ├── sql_generator.py
│   └── sql_service.py
│
├── hybrid/
│   ├── __init__.py
│   └── query_router.py
│
├── dashboard/
│   ├── __init__.py
│   └── charts.py
│
├── utils/
│   ├── __init__.py
│   └── config.py
│
└── data/
    └── uploads/

🔧 Technologies Used

Python

Streamlit

Google Gemini API

Gemini Embeddings

SQLite

Pandas

PyPDF / PDF extraction

RAG

Natural Language Processing

SQL

Render

🔑 Environment Variables

Create a .env file in the project root:

GEMINI_API_KEY=your_gemini_api_key

Do not commit .env to GitHub.

Your utils/config.py should load the key from the environment:

import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

📦 Installation

Clone the repository:

git clone https://github.com/amarcodes267/sql-rag-financial-dashboard.git
cd sql-rag-financial-dashboard

Create a virtual environment:

Windows

python -m venv .venv
.venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

▶️ Run Locally

Start Streamlit:

streamlit run app.py

The application will open at:

http://localhost:8501

📄 Using the Dashboard

Open the dashboard.

Upload a financial PDF.

Click Process Financial Report.

Wait until the report is indexed.

Enter a financial question.

The application determines whether the question should use SQL or
RAG.

RAG questions retrieve the most relevant PDF chunks.

Gemini generates the final answer using the retrieved context.

Example Questions

What was Microsoft's revenue in FY2025?

What were the major business risks mentioned in the report?

Why is investment in AI infrastructure important for Microsoft?

🔎 RAG Pipeline

The RAG system does not send the entire PDF as one search document.

The PDF is processed as:

PDF
 ↓
Extract text
 ↓
Split into chunks
 ↓
Generate embeddings
 ↓
Store indexed chunks
 ↓
Embed user question
 ↓
Calculate similarity
 ↓
Retrieve top relevant chunks
 ↓
Send context to Gemini
 ↓
Generate answer

This allows questions such as:

What were the major business risks mentioned in the report?

to retrieve the relevant section instead of returning the complete PDF.

🗃️ SQL Pipeline

Structured financial information can be stored in the SQL database.

For numerical questions, the application can:

Natural Language Question
        ↓
SQL Generator
        ↓
SQL Query
        ↓
SQLite Database
        ↓
Structured Result
        ↓
Pandas DataFrame

Example:

What was Microsoft's revenue in FY2025?

The application can return the structured financial value instead of
relying only on semantic retrieval.

🤖 Gemini

The application uses the Gemini API for:

Text embeddings

Financial question answering

Context-based answer generation

The model configured for answer generation is:

gemini-3.6-flash

Keep the API key in environment variables rather than hard-coding it in
Python files.

☁️ Render Deployment

The application can be deployed as a Streamlit service on Render.

Build Command

pip install -r requirements.txt

Start Command

streamlit run app.py --server.address 0.0.0.0 --server.port $PORT

Environment Variable

Add this in Render:

GEMINI_API_KEY = your_gemini_api_key

Do not upload your .env file to GitHub.

Important Render Consideration

The application should not load a large local LLM into the Render Free
instance.

The Gemini model is accessed through the API, so the model itself does
not need to run inside the Render container.

🔒 Security

Never commit:

.env

Never place an API key directly inside:

app.py

Use environment variables instead.

A .gitignore should include:

.env
.venv/
__pycache__/
*.pyc
data/uploads/

📊 Current Dashboard

The current application provides:

PDF upload

Document indexing status

Natural-language question input

RAG answer generation

SQL/RAG routing

Dashboard metrics

Financial report analysis

Example successful RAG response:

Question:
What was Microsoft's revenue in FY2025?

Answer:
Microsoft's revenue in FY2025 was $281.7B.

Answered using RAG

🛠️ Troubleshooting

Gemini import error

If you see:

ImportError: cannot import name 'genai' from 'google'

install the current Gemini SDK:

python -m pip install -U google-genai

Verify:

python -c "from google import genai; print('Gemini SDK OK')"

RAG search argument error

If you see:

search() missing 1 required positional argument

make sure rag_service.py exposes:

def search(query, top_k=3):
    ...

and app.py calls:

results = search(query, top_k=3)

No relevant information found

Make sure the PDF has been processed after changing the chunking or
embedding code.

Upload the PDF again and click:

Process Financial Report

before asking questions.

🎯 Project Goal

The goal of this project is to build a practical Financial
Intelligence Dashboard where structured and unstructured financial
information can be analyzed together.

Instead of manually searching through a financial report, users can ask
questions in natural language and receive answers based on the uploaded
report and structured financial data.

👨‍💻 Author

Amar Dhingra

B.Tech CSE (AI & ML)

GitHub: https://github.com/amarcodes267

⭐ Future Improvements

Better financial-table extraction

More robust SQL schema mapping

Persistent vector storage

Multi-document comparison

Financial charts and KPIs

Source/page citations in answers

Conversation history

Company comparison

Improved query routing

More accurate financial entity extraction