
import streamlit as st

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
model = ChatGroq(model ="openai/gpt-oss-120b")

from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser


class Movie(BaseModel):
    title:str
    release_year : Optional[int] = None
    genre: List[str]
    director: Optional[str] = None
    cast: List[str]
    rating:Optional[float] = None
    summary: str


parser = PydanticOutputParser(pydantic_object=Movie)


prompt = ChatPromptTemplate.from_messages([
    ("system","""
Extract movie information from the paragraph
{format_instruction}
"""),
("human","""
{paragraph}
""")
])


st.title("🎬 CineSage - Movie Information Extractor")

para = st.text_area("Enter your movie paragraph:", height=200)

if st.button("Extract Movie Information"):
    if para.strip():

        with st.spinner("Extracting movie information..."):

            final_prompt = prompt.invoke({
                "paragraph": para,
                "format_instruction": parser.get_format_instructions()
            })

            response = model.invoke(final_prompt)
            movie_data = parser.parse(response.content)

        st.success("Movie information extracted successfully!")

        st.subheader("Movie Details")

        st.write("**Title:**", movie_data.title)
        st.write("**Release Year:**", movie_data.release_year)
        st.write("**Genre:**", ", ".join(movie_data.genre))
        st.write("**Director:**", movie_data.director)
        st.write("**Cast:**", ", ".join(movie_data.cast))
        st.write("**Rating:**", movie_data.rating)

        st.subheader("Summary")
        st.write(movie_data.summary)

    else:
        st.warning("Please enter a movie paragraph.")
