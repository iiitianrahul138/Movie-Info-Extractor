import streamlit as st
from dotenv import load_dotenv
from typing import List, Optional
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# Page configuration
st.set_page_config(page_title="Movie Info Extractor", page_icon="🎬", layout="centered")

# 1. Define Pydantic Schema
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

# 2. Initialize Model, Parser & Chain (cached so it doesn't reload on every click)
@st.cache_resource
def get_chain():
    model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    parser = PydanticOutputParser(pydantic_object=Movie)
    
    # Fixed variable name from {format instructions} to {format_instructions}
    prompt = ChatPromptTemplate.from_messages([
        ("system", "Extract movie information from the paragraph.\n{format_instructions}"),
        ("human", "{Paragraph}")
    ])
    
    chain = prompt | model | parser
    return chain, parser

chain, parser = get_chain()

# 3. Streamlit UI
st.title("🎬 Movie Info Extractor")
st.subheader("Extract structured movie details from any paragraph")

paragraph = st.text_area(
    "Enter a movie description or review paragraph:",
    height=180,
    placeholder="Paste a paragraph about a movie here..."
)

if st.button("Extract Movie Details", type="primary", use_container_width=True):
    if not paragraph.strip():
        st.warning("Please enter a paragraph first.")
    else:
        with st.spinner("Analyzing paragraph..."):
            try:
                movie_data: Movie = chain.invoke({
                    "Paragraph": paragraph,
                    "format_instructions": parser.get_format_instructions()
                })

                st.success("Extraction Complete!")
                st.divider()

                # Header & Metadata Row
                st.header(f"{movie_data.title} ({movie_data.release_year or 'N/A'})")
                
                col1, col2, col3 = st.columns(3)
                col1.metric("Director", movie_data.director or "Unknown")
                col2.metric("Rating", f"{movie_data.rating}/10" if movie_data.rating is not None else "N/A")
                col3.metric("Genres", len(movie_data.genre))

                # Genres & Cast
                if movie_data.genre:
                    st.write("**Genres:** " + ", ".join(movie_data.genre))
                
                if movie_data.cast:
                    st.write("**Cast:** " + ", ".join(movie_data.cast))

                # Summary
                st.markdown("### Summary")
                st.info(movie_data.summary)

                # Expandable Raw JSON output
                with st.expander("View Raw JSON Output"):
                    st.json(movie_data.model_dump())

            except Exception as e:
                st.error(f"Failed to extract movie info: {e}")