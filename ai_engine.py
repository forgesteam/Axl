import json
import requests
from typing import Generator, List, Dict
from config import OLLAMA_BASE_URL, DEFAULT_MODEL, DEFAULT_TEMPERATURE


def check_ollama_status() -> bool:
    try:
        res = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=3)
        return res.status_code == 200
    except requests.RequestException:
        return False


def get_available_models() -> List[str]:
    try:
        res = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        res.raise_for_status()
        data = res.json()
        return [m["name"] for m in data.get("models", [])]
    except requests.RequestException:
        return [DEFAULT_MODEL]


def stream_chat_response(
    messages: List[Dict[str, str]],
    model: str = DEFAULT_MODEL,
    temperature: float = DEFAULT_TEMPERATURE,
    system_prompt: str = "",
) -> Generator[str, None, None]:
    payload_messages = []
    if system_prompt.strip():
        payload_messages.append({"role": "system", "content": system_prompt.strip()})
    payload_messages.extend(messages)

    payload = {
        "model": model,
        "messages": payload_messages,
        "stream": True,
        "options": {"temperature": temperature},
    }

    try:
        with requests.post(
            f"{OLLAMA_BASE_URL}/api/chat",
            json=payload,
            stream=True,
            timeout=120,
        ) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if line:
                    chunk = json.loads(line.decode("utf-8"))
                    content = chunk.get("message", {}).get("content", "")
                    if content:
                        yield content
                    if chunk.get("done", False):
                        break
    except requests.RequestException as exc:
        yield f"\n\n**Connection Error:** Could not reach local Ollama server (`{exc}`). Make sure Ollama is running."
