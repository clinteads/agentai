import os
from dotenv import load_dotenv

from google import genai
from google.genai import types

import argparse

from prompts import system_prompt

from call_function import available_functions, call_function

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
    for _ in range(20):
        response = client.models.generate_content(
            model=genmodel,
            contents=messages,
            config=types.GenerateContentConfig(system_instruction=system_prompt, temperature=0, tools=[available_functions]),
        )
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)
        prompt_count = response.usage_metadata.prompt_token_count
        candidate_count = response.usage_metadata.candidates_token_count
        if args.verbose == True:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_count}")
            print(f"Response tokens: {candidate_count}")
        if response.function_calls is not None:
            keep_results = []
            for call in response.function_calls:
                print(f"Calling function: {call.name}({call.args})")
                function_call_result = call_function(call)
                if not function_call_result.parts:
                    raise Exception("Missing parts in response")
                if not function_call_result.parts[0].function_response:
                    raise Exception("Missing Function response as part of response")
                if not function_call_result.parts[0].function_response.response:
                    raise Exception("Missing response in the Function Response")
                keep_results.append(function_call_result.parts[0])
                if args.verbose == True:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(types.Content(role="user", parts= keep_results))
        else:
            print(response.text)
            return
    print("Number of iterations exceeded")
    exit(1)

if __name__ == "__main__":
    main()
