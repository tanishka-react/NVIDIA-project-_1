import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
import os
from pypdf import PdfReader

# -------------------------
# Load Environment Variables
# -------------------------
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)

# -------------------------
# Streamlit Page Config
# -------------------------
st.set_page_config(
    page_title="AI Document Analyst",
    layout="wide"
)

st.title("📄 AI Document Analyst")
st.write("Upload any PDF and ask questions")

# -------------------------
# Session State
# -------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------
# Upload PDF
# -------------------------
uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

pdf_text = ""

if uploaded_file:

    pdf_reader = PdfReader(uploaded_file)

    for page in pdf_reader.pages:

        text = page.extract_text()

        if text:
            pdf_text += text + "\n"

    st.success("✅ PDF Uploaded Successfully")

# -------------------------
# Question Input
# -------------------------
query = st.text_input(
    "Ask a Question"
)

# -------------------------
# Submit Button
# -------------------------
if st.button("Submit"):

    if uploaded_file is None:
        st.warning("Please upload a PDF")

    elif query.strip() == "":
        st.warning("Please enter a question")

    else:

        with st.spinner("Generating Answer..."):

            model = genai.GenerativeModel(
                "gemini-2.5-flash"
            )

            prompt = f"""
            You are an intelligent PDF assistant.

            Answer ONLY from the document below.

            DOCUMENT:
            {pdf_text[:20000]}

            QUESTION:
            {query}
            """

            try:

                response = model.generate_content(
                    prompt
                )

                answer = response.text

                st.session_state.history.append(
                    {
                        "question": query,
                        "answer": answer
                    }
                )

            except Exception as e:

                st.error(str(e))

# -------------------------
# Chat History
# -------------------------
if st.session_state.history:

    st.subheader("💬 Chat History")

    for item in reversed(st.session_state.history):

        st.markdown(
            f"Question: {item['question']}"
        )

        st.markdown(
            f"Answer: {item['answer']}"
        )

        st.markdown("---")