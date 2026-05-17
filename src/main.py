from register_db import register_database
import ollama
import json
from extractor.prompt.detect_intents import (
    DETECT_INTENTS_PROMPT
)


def test_ollama():
    response = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {
                "role": "user",
                "content": "Say hello in JSON."
            }
        ]
    )
    print(response["message"]["content"])

def main():
    print(DETECT_INTENTS_PROMPT)
    # test_ollama()
    # register_database()

if __name__ == "__main__":
    main()