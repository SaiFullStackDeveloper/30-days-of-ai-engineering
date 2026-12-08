import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model_name = os.getenv("GEMINI_MODEL")

# Initialize the GenAI client with the API key
client = genai.Client(api_key=api_key)

chat = client.chats.create(model=model_name)

response = chat.send_message(
    message="Hello, how are you?", 
)
print('GEMINI RESPONSE:', response.text)

response = chat.send_message(
    "What is machine learning?"
)

print("Gemini:", response.text)

response = chat.send_message(
    "Give me a practical example."
)

print("Gemini practical example -->:", response.text)

history = chat.get_history()

print("--------------------------")
print ("Conversation History:",history)