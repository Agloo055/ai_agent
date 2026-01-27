import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt

from config import MAX_ITERS

from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file

from functions.call_function import call_function

def main():
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("No api key found")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]
    
    if args.verbose:
        print(f"User prompt: {args.prompt}")

    print("Response:")
    for i in range(20):
        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                return
        except Exception as e:
            print(f"Error: {e}") 

    print(f"Maximum iterations ({MAX_ITERS}) reached")
    sys.exit(1)
        

def generate_content(client, messages, verbose):
    available_functions = types.Tool(
        function_declarations=[schema_get_files_info,schema_get_file_content,schema_write_file, schema_run_python_file],
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )

    if response.usage_metadata == None:
        raise RuntimeError("Api request failed")
    
    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
    if response.candidates:
        for message in response.candidates:
            if message.content:
                messages.append(message.content)

    if not response.function_calls:
        return response.text  

    results = []
    for function_call in response.function_calls:
        function_call_result = call_function(function_call, verbose)
        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
            or not function_call_result.parts[0].function_response.response
        ):
            raise Exception("Error: function call response does not exist")
        
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

        results.append(function_call_result.parts[0])

    messages.append(types.Content(role="user", parts=results))

main()