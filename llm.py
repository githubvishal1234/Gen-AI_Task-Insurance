import requests
import json
import re
from prompt import EXTRACTION_PROMPT

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3"

EXPECTED_KEYS = ["customer_name", "policy_number", "claim_amount", "date"]

def safe_parse(text: str):
    result = {key: None for key in EXPECTED_KEYS}

    for key in EXPECTED_KEYS:
        pattern = rf'"{key}"\s*:\s*(null|"[^"]*"|\d+(\.\d+)?)'
        match = re.search(pattern, text)
        if match:
            value = match.group(1)
            if value == "null":
                result[key] = None
            elif value.startswith('"'):
                result[key] = value.strip('"')
            else:
                result[key] = float(value)

    return result

def call_llm(text: str):
    payload = {
        "model": MODEL_NAME,
        "prompt": EXTRACTION_PROMPT.format(text=text),
        "stream": False,
        "options": {"temperature": 0}
    }

    response = requests.post(OLLAMA_URL, json=payload)
    response.raise_for_status()

    raw = response.json()["response"]
    return safe_parse(raw)
