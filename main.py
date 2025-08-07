import os 
import re
import sys
from dotenv import load_dotenv 
from google import genai
from google.genai import types
from prompts import system_prompt
from models import gemini
from functions.call_function import available_functions, call_function

def main():

    verbose = False

    # Get string prompt argument to feed to Gemini
    if len(sys.argv) < 2: 
        print("No prompt provided")
        exit(1)
    elif len(sys.argv[1]) == 0: 
        print("Prompt string cannot be empty")
        exit(1)

    if len(sys.argv) == 3:
        if sys.argv[2] == "--verbose": 
            verbose=True

    user_prompt = sys.argv[1]

    # Assign a role and list of parts to provide context for ongoing conversations
    messages = [
            types.Content(role="user", parts=[types.Part(text=user_prompt)]),
    ]

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    client = genai.Client(api_key=api_key)

    prompt_count = 1

    while prompt_count < 20:
        response = client.models.generate_content(
            model=gemini,
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
        )

        # Get gemini API metadata as a string
        response.usage_metadata = str(response.usage_metadata) 

        # Extract candidates_token_count and prompt_token_count from response metadata
        prompt_match = re.search(r'prompt_token_count=(\d+)', response.usage_metadata) 
        response_match = re.search(r'candidates_token_count=(\d+)', response.usage_metadata) 

        prompt_token_count = prompt_match.group(1) if prompt_match else None
        response_token_count = response_match.group(1) if response_match else None

        if verbose: 
            print(f"User prompt: {user_prompt}")
            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {response_token_count}")
            print(f"Prompt count: {prompt_count}")

        # If there were no function calls then return the text portion of the response
        if not response.function_calls:
            print(f'{response.text}')
            return

        function_responses = []

        # Call each function that the AI included in its response
        for function_call_part in response.function_calls: 
            function_response_part = call_function(function_call_part, verbose=True)

            if not function_response_part.parts[0].function_response.response: 
                raise Exception("empty function call response")

            if verbose: 
                print(f"-> {function_response_part.parts[0].function_response.response}")

            function_responses.append(function_response_part.parts[0])

        if not function_responses: 
            raise Exception("no function responses generated, exiting.") 

        if not response.candidates:
            raise Exception("there was no response from the model, exiting.")

        # Now we loop through the response candidates and append them back to our prompt
        for response_candidate in response.candidates: 
            if verbose: 
                print(f'The model responded with: "{response_candidate.content}"')
            # Append the content from the model's response
            messages.append(response_candidate.content)
            # Append any function responses
            messages.append(types.Content(role="tool", parts=function_responses))

        prompt_count += 1


if __name__ == "__main__":
    main()
