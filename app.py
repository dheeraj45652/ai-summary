
import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai
import os

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    api_key = st.secrets["GEMINI_API_KEY"]

client = genai.Client(api_key=api_key)

# App title
st.title("AI Document Summarizer")

st.write("Upload your PDF and choose what you want to generate.")

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type="pdf"
)

# Choose output
option = st.selectbox(
    "What do you want to generate?",
    ["Summary", "Exam Ready", "Important Questions", "Bullet Points"]
)

# Generate button
if st.button("Generate"):

    if uploaded_file is None:
        st.warning("Please upload a PDF first.")

    else:
        # Extract text from PDF
        reader = PdfReader(uploaded_file)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        # Create instructions for AI
        prompt = f"""
You are a helpful study assistant.

The user wants: {option}

Use the following document to generate the requested output.

Document:
{text}
"""

        # Send document to Gemini
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        # Display result
        st.subheader(option)
        st.write(response.text)
