
import argparse #argparse is Python's built-in module for reading command-line arguments
import sys

from ask import ask
from schema import Extracted


# Read text supplied from the command line
parser = argparse.ArgumentParser(
    description="Extract job information into JSON"
)

# add_argument() is object of ArgumentParser
parser.add_argument(
    "text",
    help="Job description text"
)

args = parser.parse_args() #reads the actual command-line input and stores it in an object called args.
#print ("input taken from user " + args.text)


# Read prompt instructions from the prompt file
with open("prompts/extract.txt", "r", encoding="utf-8") as file:
    prompt_template = file.read()

#print("Prompt template read from file:",prompt_template)

# Add the job description to the prompt
prompt = f"{prompt_template}\n\nJob description:\n{args.text}"

#print("Prompt template read from after concat:",prompt)
#print("Schema used for validation:", Extracted)

try:
    result = ask(
        prompt=prompt,
        schema=Extracted,
        tries=3
    )
    #print ("here")
    # Print only valid JSON to standard output
    print(result.model_dump_json(indent=2))

except Exception as err:
    print(f"Error: {err}", file=sys.stderr)
    sys.exit(1)
