import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key == None:
    raise RuntimeError("No api key found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
user_prompt = parser.parse_args()

available_functions = types.Tool(
    function_declarations=[schema_get_files_info,schema_get_file_content,schema_write_file, schema_run_python_file],
)



messages = [types.Content(role="user", parts=[types.Part(text=user_prompt.prompt)])]

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt
    ),
)

if response.usage_metadata == None:
    raise RuntimeError("Api request failed")

if user_prompt.verbose == True:
    print(f"User prompt: {user_prompt.prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
print("Response:")
try:
    for function_call in response.function_calls:
        print(f"Calling function: {function_call.name}({function_call.args})")
except Exception as e:
    print(f"Error: {e}")