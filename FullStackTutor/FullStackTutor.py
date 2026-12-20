import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("Api Key not found")

if api_key.strip() != api_key:
    raise ValueError("Api Key contain extra spaces")

print("Api Key Fetched")

client = OpenAI(api_key=api_key)

response = client.responses.create(
    model= "gpt-6-luna",
    instructions= "You are a good Full Stack teacher",
    input= "Full Form of HTML"
)

print(response.output_text)