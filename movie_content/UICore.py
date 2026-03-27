import streamlit as st
import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(page_title="Movie Info Extractor", page_icon="🎬")

# Initialize Model
@st.cache_resource
def load_model():
    return ChatMistralAI(model="mistral-small-2506")

model = load_model()

# Define the Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", """
You are a professional Movie Information Extraction Assistant.

Your task:
Extract useful structured information from a movie paragraph and present it in a clean format.

Rules:
- Do NOT add explanations
- Do NOT add extra commentary
- Follow the exact format
- If information is missing -> write NULL
- Keep summary short (2-3 lines max)
- Do NOT guess unknown facts

Output Format:

Movie Title:
Release Year:
Genre:
Director:
Main Cast:
Setting/Location:
Plot:
Themes:
Ratings:
Notable Features:

Short Summary:
"""),
    ("human", "Extract information from this paragraph:\n{paragraph}")
])

# UI Layout
st.title("🎬 Movie Information Extractor")
st.markdown("Paste a movie description below to extract structured data automatically.")

# Input area
para = st.text_area("Enter a movie paragraph:", height=200, placeholder="Interstellar is a visually stunning science fiction epic...")

if st.button("Extract Information"):
    if para.strip():
        with st.spinner("Analyzing text..."):
            try:
                # Chain execution
                final_prompt = prompt.invoke({"paragraph": para})
                response = model.invoke(final_prompt)
                
                # Output area
                st.subheader("Extracted Details")
                st.code(response.content, language="markdown")
                
                st.success("Extraction complete!")
            except Exception as e:
                st.error(f"An error occurred: {e}")
    else:
        st.warning("Please enter some text first.")

# Sidebar info
st.sidebar.title("About")
st.sidebar.info("This tool uses LangChain and Mistral AI to parse unstructured movie descriptions into organized data.")