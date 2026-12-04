import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel
from typing import Optional



load_dotenv()

client = genai.Client(
    api_key=os.environ.get("GENAI_API_KEY"),
)

class DocumentInfo(BaseModel):
    title: str
    author: str
    publication_year: Optional[int]
    summary: str

document = """
Machine Learning Basics

Author: John Smith
Publication Year: 2024

This document introduces machine learning,
including supervised learning, unsupervised
learning, and practical applications.
"""

response = client.models.generate_content(
    model=os.environ.get("GEMINI_MODEL"),
    contents=f"""
    Extract the document information.
    Document:
        {document}
        """,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=DocumentInfo
    )
)

result = DocumentInfo.model_validate_json(response.text)
print(result)
print(result.title)
print(result.publication_year)

