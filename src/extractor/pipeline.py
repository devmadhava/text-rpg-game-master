import json
from pathlib import Path
from extractor.prompt.detect_intents import (
    DETECT_INTENTS_PROMPT
)
import ollama

def detect_intents(chat_text):
    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {
                "role": "system",
                "content": DETECT_INTENTS_PROMPT
            },
            {
                "role": "user",
                "content": chat_text
            }
        ]
    )

    raw_content = (
        response["message"]["content"]
    )

    try:

        parsed_json = json.loads(
            raw_content
        )

        return parsed_json

    except Exception as e:

        print(
            "Failed to parse JSON response."
        )

        print(raw_content)

        raise e


if __name__ == "__main__":
    test_chat = """
    Kemmy quietly apologized to Ellania
    near the campfire after the argument.
    """

    result = detect_intents(
        test_chat
    )

    print(
        json.dumps(
            result,
            indent=2,
            ensure_ascii=False
        )
    )
