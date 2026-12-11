from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import List,Optional
from langchain_core.output_parsers import PydanticOutputParser
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI

model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

class Movie(BaseModel):
    title : str
    release_year : Optional[int]
    genre : List[str]
    director : Optional[str]
    cast : List[str]
    rating : Optional[float]
    summary : str

parser=PydanticOutputParser(pydantic_object=Movie)


prompt=ChatPromptTemplate.from_messages([
    ('system',"""
Extract movie information from the paragraph
    {format instructions}
"""),
('human',"{Paragraph}")
]
)
para=input("Give your Paragraph : ")
final_prompt=prompt.invoke(
    {"Paragraph":para
     ,"format instructions":parser.get_format_instructions()
    }
)
response=model.invoke(final_prompt)
print(response.text)