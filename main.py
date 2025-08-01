import os 
import re
import sys
from dotenv import load_dotenv 
from google import genai
from google.genai import types
from prompts import system_prompt
from models import gemini
from functions.get_files_info import schema_get_files_info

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

# List available functions
available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
    ]
)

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

# If there were function calls used to generate the response, then print them
if response.function_calls: 
    print(f"Calling function: ")
    for function_call in response.function_calls: 
        print(f'\t{function_call.name}({function_call.args})')
    #print(f"Code execution result: {response.code_execution_result}")
else:
    # Otherwise just print the text portion of our response
    print(response.text)

if verbose: 
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {prompt_token_count}")
    print(f"Response tokens: {response_token_count}")

