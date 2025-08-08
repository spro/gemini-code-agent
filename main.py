import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import write_file, schema_write_file

from prompts import system_prompt

# Setup
# --------------------------------------------------------------------

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

parser = argparse.ArgumentParser(prog="Gemini LLM Test")
parser.add_argument("prompt")
parser.add_argument("-v", "--verbose", action="store_true")

args = parser.parse_args()

# Function definitions
# --------------------------------------------------------------------

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_file_content,
        schema_run_python_file,
        schema_write_file,
    ]
)


function_handlers = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file,
}


# Function execution
# --------------------------------------------------------------------


def call_function(function_call_part, verbose=False):
    function_name = function_call_part.name
    function_args = function_call_part.args

    if verbose:
        print(f"- Calling function: {function_name}({function_args})")
    else:
        print(f"- Calling function: {function_name}")

    if function_name not in function_handlers:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                ),
            ],
        )

    function_handler = function_handlers[function_name]
    function_result = function_handler("./calculator", **function_args)

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            ),
        ],
    )


# Run
# --------------------------------------------------------------------

def main():
    if args.verbose:
        print("- User prompt:", args.prompt)

    messages = [
        types.Content(role="user", parts=[types.Part(text=args.prompt)]),
    ]
    client = genai.Client(api_key=api_key)
    call_client(client, messages, 0)

def call_client(client, messages, depth):
    if args.verbose:
        print("+ Call client with messages:")
        for message in messages:
            print(f"    + {message.role}: {message.parts}")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            tools=[available_functions],
            thinking_config=types.ThinkingConfig(thinking_budget=0),
        ),
    )

    handle_response(client, messages, response, depth)

def handle_response(client, messages, response, depth):
    for candidate in response.candidates:
        # print("Response candidate", candidate.content)
        messages.append(candidate.content)

    should_continue = False

    # Handle function calls
    if response.function_calls:
        for function_call_part in response.function_calls:
            function_call_result = call_function(function_call_part, verbose=args.verbose)
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
            messages.append(function_call_result)
            should_continue = True

    # Handle text response
    else:
        print(response.text)

    if args.verbose:
        print()
        print("- Depth:", depth)
        print("- Prompt tokens:", response.usage_metadata.prompt_token_count)
        print("- Response tokens:", response.usage_metadata.candidates_token_count)
        print()

    if depth > 5:
        print("x Too many loops")
    elif should_continue:
        call_client(client, messages, depth+1)

main()
