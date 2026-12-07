"""Minimal client for free LLM APIs (OpenAI-compatible chat endpoints).

Supported providers (all have a free tier or are free to run locally):
  groq        https://console.groq.com/keys
  gemini      https://aistudio.google.com/apikey
  openrouter  https://openrouter.ai/keys   (models ending in ":free")
  ollama      https://ollama.com           (runs locally, no key)

Configure with environment variables (or a .env file next to this repo):
  LLM_PROVIDER   one of the names above (default: groq)
  LLM_API_KEY    API key for the provider (not needed for ollama)
  LLM_MODEL      optional; overrides the provider's default model
  LLM_BASE_URL   optional; overrides the provider's base URL
"""

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

PROVIDERS = {
    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "model": "llama-3.3-70b-versatile",
    },
    "gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai",
        "model": "gemini-2.5-flash",
    },
    "openrouter": {
        "base_url": "https://openrouter.ai/api/v1",
        "model": "meta-llama/llama-3.3-70b-instruct:free",
    },
    "ollama": {
        "base_url": "http://localhost:11434/v1",
        "model": "llama3.2",
    },
}


def load_dotenv(path: Path = Path(__file__).resolve().parent.parent / ".env") -> None:
    """Load KEY=VALUE lines from .env without overriding real env vars."""
    if not path.is_file():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


class LLM:
    def __init__(self, provider=None, api_key=None, model=None, base_url=None):
        load_dotenv()
        self.provider = (provider or os.getenv("LLM_PROVIDER", "groq")).lower()
        if self.provider not in PROVIDERS:
            raise ValueError(f"Unknown provider {self.provider!r}; choose from {list(PROVIDERS)}")
        defaults = PROVIDERS[self.provider]
        self.api_key = api_key or os.getenv("LLM_API_KEY", "")
        self.model = model or os.getenv("LLM_MODEL") or defaults["model"]
        self.base_url = (base_url or os.getenv("LLM_BASE_URL") or defaults["base_url"]).rstrip("/")
        if not self.api_key and self.provider != "ollama":
            raise ValueError(f"LLM_API_KEY is not set for provider {self.provider!r}")

    def chat(self, messages, temperature=0.7, max_tokens=1024) -> str:
        """Send a list of {"role", "content"} messages; return the reply text."""
        body = json.dumps({
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }).encode()
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        req = urllib.request.Request(f"{self.base_url}/chat/completions", data=body, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=120) as resp:
                data = json.load(resp)
        except urllib.error.HTTPError as e:
            raise RuntimeError(f"{self.provider} API error {e.code}: {e.read().decode(errors='replace')}") from e
        return data["choices"][0]["message"]["content"]

    def ask(self, prompt: str, system: str | None = None, **kwargs) -> str:
        messages = [{"role": "system", "content": system}] if system else []
        messages.append({"role": "user", "content": prompt})
        return self.chat(messages, **kwargs)


def main() -> None:
    llm = LLM()
    if len(sys.argv) > 1:
        print(llm.ask(" ".join(sys.argv[1:])))
        return
    print(f"Chatting with {llm.provider}/{llm.model}. Ctrl+D or 'exit' to quit.")
    history = []
    while True:
        try:
            prompt = input("> ").strip()
        except EOFError:
            break
        if prompt in ("exit", "quit"):
            break
        if not prompt:
            continue
        history.append({"role": "user", "content": prompt})
        reply = llm.chat(history)
        history.append({"role": "assistant", "content": reply})
        print(reply)


if __name__ == "__main__":
    main()
