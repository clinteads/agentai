import os
from dotenv import load_dotenv

from google import genai
from google.genai import types

import argparse

from prompts import system_prompt

from call_function import available_functions

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("API_KEY not found")

client = genai.Client(api_key=api_key)
genmodel = 'gemini-2.5-flash'


def main():
    # print("Hello from aiagent!")
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    response = client.models.generate_content(
        model=genmodel,
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0, tools=[available_functions]),
    )
    prompt_count = response.usage_metadata.prompt_token_count
    candidate_count = response.usage_metadata.candidates_token_count
    if args.verbose == True:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_count}")
        print(f"Response tokens: {candidate_count}")
    if response.function_calls is not None:
        for call in response.function_calls:
            model_args = dict(call.args)
            filter_args = {}
            if call.name == 'get_file_content':
                filter_args['file_path'] = model_args['file_path']
            elif call.name == 'write_file':
                filter_args['file_path'] = model_args['file_path']
                filter_args['content'] = model_args['content']
            elif call.name == 'run_python_file':
                filter_args['file_path'] = model_args['file_path']
                if 'args' in model_args:
                    filter_args['args'] = model_args['args']
            elif call.name =='get_files_info':
                filter_args['directory'] = model_args['directory']


            print(f"Calling function: {call.name}({filter_args})")
    print(response.text)

if __name__ == "__main__":
    main()
