import os
from dotenv import load_dotenv
from google import genai
import argparse

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("No api key found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("prompt", type=str, help="User prompt")
user_prompt = parser.parse_args()

generated_content = client.models.generate_content(model='gemini-2.5-flash',contents=user_prompt.prompt)

if generated_content.usage_metadata == None:
    raise RuntimeError("Api request failed")

print(f"User prompt: {user_prompt.prompt}")
print(f"Prompt tokens: {generated_content.usage_metadata.prompt_token_count}")
print(f"Response tokens: {generated_content.usage_metadata.candidates_token_count}")
print("Response:")
print(generated_content.text)