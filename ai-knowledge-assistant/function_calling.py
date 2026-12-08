from google.genai import types
import os
from dotenv import load_dotenv
from google import genai


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def calculator(operation:str, a : float, b : float) -> float:
    """
    Perform basic mathematical calculations.

    Args:
        operation: add, subtract, multiply, or divide.
        a: First number.
        b: Second number.
    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b != 0:
            return a / b
        else:
            raise ValueError("Cannot divide by zero.")
    else:
        raise ValueError("Invalid operation. Supported operations are: add, subtract, multiply, divide.")


response = client.models.generate_content (
    
    model=os.getenv("GEMINI_MODEL"),
    # contents="""Calculate 125 multiplied by 2.""",
    contents="""divide 125 by 2.""",
    config= types.GenerateContentConfig(
        tools = [calculator]
    )   
)

print(response.text)
