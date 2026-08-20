import os

import streamlit as st
import pandas as pd

from google import genai

from utils.config import GEMINI_API_KEY

from database.database import engine
from database.schema import init_db

from extraction.pdf_extractor import extract_text_from_pdf
from extraction.financial_extractor import extract_financial_metrics

from rag.rag_service import index_documents, search

from sql_engine.sql_service import execute_query
from sql_engine.sql_generator import generate_sql_from_nl

from hybrid.query_router import route_query

from dashboard.charts import render_chart


# ---------------------------------------------------------
# DATABASE
# ---------------------------------------------------------

init_db()


# ---------------------------------------------------------
# STREAMLIT CONFIG
# ---------------------------------------------------------

st.set_page_config(
    page_title="SQL RAG Financial Dashboard",
    layout="wide"
)


# ---------------------------------------------------------
# GEMINI
# ---------------------------------------------------------

client = genai.Client(
    api_key=GEMINI_API_KEY
)

GEMINI_MODEL = "gemini-3.6-flash"


# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------

if "docs" not in st.session_state:
    st.session_state.docs = []

if "indexed" not in st.session_state:
    st.session_state.indexed = False


# ---------------------------------------------------------
# TITLE
# ---------------------------------------------------------

st.title("SQL RAG Financial Dashboard")

st.caption(
    "Analyze financial reports using SQL, RAG, and AI."
)


# ---------------------------------------------------------
# SIDEBAR
# ---------------------------------------------------------

with st.sidebar:

    st.header("Upload PDF")

    uploaded_file = st.file_uploader(
        "Choose a PDF",
        type="pdf"
    )

    if uploaded_file:

        os.makedirs(
            "data/uploads",
            exist_ok=True
        )

        file_path = os.path.join(
            "data",
            "uploads",
            uploaded_file.name
        )

        with open(file_path, "wb") as f:
            f.write(
                uploaded_file.getbuffer()
            )

        if st.button(
            "Process Financial Report",
            use_container_width=True
        ):

            try:

                with st.spinner(
                    "Processing financial report..."
                ):

                    # -----------------------------------------
                    # EXTRACT PDF TEXT
                    # -----------------------------------------

                    text = extract_text_from_pdf(
                        file_path
                    )

                    if not text or not text.strip():

                        st.error(
                            "Could not extract text from PDF."
                        )

                        st.stop()


                    # -----------------------------------------
                    # SAVE DOCUMENT
                    # -----------------------------------------

                    st.session_state.docs = [
                        text
                    ]


                    # -----------------------------------------
                    # INDEX RAG
                    # -----------------------------------------

                    index_documents(
                        [text]
                    )

                    st.session_state.indexed = True


                st.success(
                    "Financial report processed successfully!"
                )

            except Exception as e:

                st.error(
                    f"Processing failed: {e}"
                )


# ---------------------------------------------------------
# MAIN COLUMNS
# ---------------------------------------------------------

col1, col2 = st.columns(
    [2, 1]
)


# =========================================================
# LEFT COLUMN
# =========================================================

with col1:

    st.subheader(
        "Natural Language Query"
    )

    query = st.text_input(
        "Ask a question about your financial data",
        placeholder="Example: What were the major business risks?"
    )


    if query:

        if not st.session_state.indexed:

            st.warning(
                "Please upload and process a financial PDF first."
            )

            st.stop()


        # =================================================
        # ROUTE QUESTION
        # =================================================

        try:

            route = route_query(
                query
            )

        except Exception:

            route = "rag"


        # =================================================
        # SQL
        # =================================================

        if route == "sql":

            try:

                with st.spinner(
                    "Analyzing financial data..."
                ):

                    sql = generate_sql_from_nl(
                        query
                    )

                    results = execute_query(
                        sql
                    )


                if results:

                    df = pd.DataFrame(
                        results
                    )

                    st.subheader(
                        "Answer"
                    )

                    st.dataframe(
                        df,
                        use_container_width=True
                    )

                    try:

                        render_chart(
                            df
                        )

                    except Exception:
                        pass

                else:

                    st.info(
                        "No matching financial data was found."
                    )


            except Exception as e:

                st.error(
                    f"SQL Error: {e}"
                )


        # =================================================
        # RAG
        # =================================================

        else:

            try:

                with st.spinner(
                    "Searching the financial report..."
                ):

                    rag_results = search(
                        query,
                        top_k=3
                    )


                if not rag_results:

                    st.warning(
                        "No relevant information was found in the uploaded financial report."
                    )

                else:

                    # -----------------------------------------
                    # BUILD CONTEXT
                    # -----------------------------------------

                    context_parts = []

                    for result in rag_results:

                        text = result.get(
                            "text",
                            ""
                        )

                        if text.strip():

                            context_parts.append(
                                text
                            )


                    context = "\n\n".join(
                        context_parts
                    )


                    prompt = f"""
You are a financial report question-answering assistant.

Answer the user's question using ONLY the provided
financial report context.

USER QUESTION:
{query}

FINANCIAL REPORT CONTEXT:
{context}

IMPORTANT RULES:

1. Answer only from the provided context.
2. Do not use outside knowledge.
3. Do not invent numbers or facts.
4. If the context does not contain the answer, say:
   "The uploaded financial report does not provide enough
   information to answer this question."
5. Give a direct and concise answer.
6. If there are multiple risks, list them clearly.
7. If the question asks for a number, include the number.
"""



                    with st.spinner(
                        "Generating answer..."
                    ):

                        response = client.models.generate_content(
                            model=GEMINI_MODEL,
                            contents=prompt
                        )


                    answer = response.text

                    st.subheader(
                        "Answer"
                    )

                    st.write(
                        answer
                    )

                    st.success(
                        "Answered using RAG"
                    )
            except Exception as e:

                st.error(
                    f"RAG Error: {e}"
                )


with col2:

    st.subheader(
        "Dashboard Metrics"
    )

    st.metric(
        "Total Documents Indexed",
        len(st.session_state.docs)
    )

    st.metric(
        "RAG Status",
        "Ready"
        if st.session_state.indexed
        else "Not Ready"
    )