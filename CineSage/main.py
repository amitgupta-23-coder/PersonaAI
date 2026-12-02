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

para = input("give your paragraph :  ")


final_prompt = prompt.invoke({
    "paragraph": para,
    "format_instruction": parser.get_format_instructions()
})

response = model.invoke(final_prompt)
movie_data = parser.parse(response.content)

print(movie_data)