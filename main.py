import os
from dotenv import load_dotenv

from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("API_KEY not found")

client = genai.Client(api_key=api_key)
genmodel = 'gemini-2.5-flash'


def main():
    print("Hello from aiagent!")
    response = client.models.generate_content(
        model=genmodel,
        contents="Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    )
    prompt_count = response.usage_metadata.prompt_token_count
    candidate_count = response.usage_metadata.candidates_token_count
    print(f"Prompt tokens: {prompt_count}")
    print(f"Response tokens: {candidate_count}")
    print(response.text)

if __name__ == "__main__":
    main()
