import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not configured")

client = genai.Client(api_key=api_key)

MODEL_NAME = "gemini-3.5-flash-lite"


def generate_response(prompt: str) -> str:

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt
    )

    return response.text

from google.genai import types
def generate_sys_response(prompt: str) -> str:

    response = client.models.generate_content(
        model=MODEL_NAME,

        contents="""
        Explain what a Python decorator is.
        Give one practical example.
        """,

        config=types.GenerateContentConfig(

            system_instruction="""
            You are a senior Python developer
            teaching a junior developer.

            Follow these rules:
            1. Use simple English.
            2. Explain technical concepts clearly.
            3. Give practical examples.
            4. Avoid unnecessary theory.
            """,

            temperature=0.3,

            max_output_tokens=300
        )
    )

    print(response.text)




