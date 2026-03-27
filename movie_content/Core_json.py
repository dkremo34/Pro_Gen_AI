from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
from typing import Optional, List
from langchain_core.output_parsers import PydanticOutputParser
from langchain_mistralai import ChatMistralAI

import os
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

parser = PydanticOutputParser(pydantic_object=MovieInfo)

model = ChatMistralAI(model="mistral-small-2506")  

prompt = ChatPromptTemplate.from_messages( 
    (
        [
            ("system", """ 
            extract move information from paragraph
            {formate_instructions}
            """
            ),
            ("human", """
            extract information from this paragraph:
            {paragraph}
            """
            )  
        ]
    )
)
para = input("Enter a movie paragraph: ")
final_prompt = prompt.invoke({"paragraph": para, "formate_instructions": parser.get_format_instructions()})
response = model.invoke(final_prompt)
print(response)