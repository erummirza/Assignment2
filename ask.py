

import sys
from pydantic import BaseModel, ValidationError
from groq_service import call_model


def ask(prompt: str, schema: type[BaseModel], tries: int = 3):

    message = prompt

    for attempt in range(tries):

        print(f"Attempt {attempt + 1} of {tries}", file=sys.stderr)

        text = call_model(message)

        try:
            # model_validate_json() validates the JSON using the Pydantic schema.
            result = schema.model_validate_json(text)
            return result

        except ValidationError as err:
            print("Validation Error:", file=sys.stderr)
            print(err, file=sys.stderr)

            message = (
                f"{prompt}\n\n"
                f"Your previous response was invalid.\n"
                f"Validation error: {err}\n"
                "Please return corrected JSON only."
            )

    raise RuntimeError("Model could not return valid JSON after 3 attempts")
