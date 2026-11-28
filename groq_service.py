
import os
import sys
import requests
from dotenv import load_dotenv

# Read API key and model name from .env
load_dotenv(override=True)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")


def call_model(prompt):

    #print("Calling model with prompt:", prompt, file=sys.stderr)

    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing from .env")

    # Groq API URL
    url = "https://api.groq.com/openai/v1/chat/completions"

    # Headers
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {GROQ_API_KEY}"
    }

    # Prepare payload
    payload = {
        "model": GROQ_MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    # Send request to Groq
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=120
    )

    #print(response.json(), file=sys.stderr)

    response.raise_for_status()

    data = response.json()
    result = data["choices"][0]["message"]["content"] #extracts the AI-generated text:

   # file=sys.stderr = This prints whatever text is stored inside the result variable.
  
    #print("Groq Response:", file=sys.stderr)  

    
    #print(result, file=sys.stderr)

    return result
