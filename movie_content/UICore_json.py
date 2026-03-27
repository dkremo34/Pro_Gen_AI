import streamlit as st
import os
from dotenv import load_dotenv
from typing import Optional, List
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

# 1. Setup and Schema
load_dotenv()

class MovieInfo(BaseModel):
    title: Optional[str]
    release_year: Optional[int]
    genre: Optional[str]
    director: Optional[str]
    main_cast: Optional[List[str]]
    setting_location: Optional[str]
    plot: Optional[str]
    themes: Optional[List[str]]
    ratings: Optional[float]
    notable_features: Optional[str]
    short_summary: Optional[str]

# 2. Page Config
st.set_page_config(page_title="CinemaData AI", page_icon="🍿", layout="wide")

# 3. Initialize Logic
@st.cache_resource
def get_llm_chain():
    model = ChatMistralAI(model="mistral-small-2506")
    parser = PydanticOutputParser(pydantic_object=MovieInfo)
    
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Extract movie information from the paragraph accurately.\n{format_instructions}"),
        ("human", "Extract information from this paragraph:\n{paragraph}")
    ])
    return prompt, model, parser

prompt_template, llm, output_parser = get_llm_chain()

# 4. Sidebar & Header
st.title("🍿 CinemaData AI")
st.subheader("Turn messy movie descriptions into structured data")

with st.sidebar:
    st.header("Settings")
    st.info("This app uses Mistral AI and Pydantic to ensure data integrity.")
    if st.button("Clear History"):
        st.rerun()

# 5. User Input
para = st.text_area(
    "Paste the movie paragraph here:", 
    placeholder="Example: Interstellar is a 2014 sci-fi epic directed by Christopher Nolan...",
    height=150
)

if st.button("🚀 Extract Structured Data", type="primary"):
    if not para.strip():
        st.warning("Please enter a paragraph first!")
    else:
        with st.spinner("Processing with AI..."):
            try:
                # Chain Execution
                format_instructions = output_parser.get_format_instructions()
                final_prompt = prompt_template.invoke({
                    "paragraph": para, 
                    "format_instructions": format_instructions
                })
                
                raw_response = llm.invoke(final_prompt)
                # Parse the raw string into the Pydantic object
                movie_data = output_parser.parse(raw_response.content)

                # 6. User Friendly Display
                st.divider()
                
                col1, col2 = st.columns([1, 1])

                with col1:
                    st.markdown(f"### 🎬 {movie_data.title or 'Unknown Title'}")
                    st.write(f"**Year:** {movie_data.release_year or 'N/A'}")
                    st.write(f"**Director:** {movie_data.director or 'N/A'}")
                    st.write(f"**Genre:** {movie_data.genre or 'N/A'}")
                    st.write(f"**Rating:** ⭐ {movie_data.ratings or 'N/A'}")
                    
                    st.markdown("#### 🎭 Main Cast")
                    if movie_data.main_cast:
                        st.write(", ".join(movie_data.main_cast))
                    else:
                        st.write("NULL")

                with col2:
                    st.markdown("#### 📝 Short Summary")
                    st.info(movie_data.short_summary or "No summary available.")
                    
                    st.markdown("#### 📍 Setting")
                    st.write(movie_data.setting_location or "NULL")

                st.divider()
                
                # Expandable technical views
                with st.expander("View Full Plot & Themes"):
                    st.write(f"**Plot:** {movie_data.plot}")
                    st.write(f"**Themes:** {', '.join(movie_data.themes) if movie_data.themes else 'NULL'}")
                    st.write(f"**Notable Features:** {movie_data.notable_features}")

                with st.expander("View Raw JSON Data"):
                    st.json(movie_data.dict())

            except Exception as e:
                st.error(f"Extraction failed: {e}")