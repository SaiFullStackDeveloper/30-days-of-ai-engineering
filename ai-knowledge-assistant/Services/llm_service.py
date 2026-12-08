import os
from dotenv import load_dotenv
from google import genai
import time

load_dotenv() #refresh from .env file

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("GEMINI_MODEL")
prompt = "Explain RAG in approximately 200 words.`"



# Before stream(chunk by chunk loading text)
response = client.models.generate_content(
    model=MODEL,
    contents=prompt
)

print(response.text)

# After stream(chunk by chunk loading text)

start = time.perf_counter()
ttft = None 

response_stream = client.models.generate_content_stream(
    model=MODEL,
    contents=prompt,
)

for chunk in response_stream:
    if chunk.text:
        if ttft is None:
            ttft = time.perf_counter() - start
        print(chunk.text, end="", flush=True) #flush=True : Displays output immediately

print("\n\n--------------------------\n\n")
result = client.models.count_tokens(
    model=MODEL,
    contents=prompt
)

usage = response.usage_metadata

print("Input tokens -->", result.total_tokens)

print("Input:", usage.prompt_token_count)
print("Output:", usage.candidates_token_count)
print("Total:", usage.total_token_count)
print("Time to first token (TTFT):", ttft, "seconds")