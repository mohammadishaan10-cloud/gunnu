# gunnu

## Free LLM API setup

A tiny Python client (standard library only, Python 3.10+) for free LLM APIs that speak the OpenAI chat format.

| Provider | Get a free key | Default model |
|---|---|---|
| `groq` | https://console.groq.com/keys | `llama-3.3-70b-versatile` |
| `gemini` | https://aistudio.google.com/apikey | `gemini-2.5-flash` |
| `openrouter` | https://openrouter.ai/keys | `meta-llama/llama-3.3-70b-instruct:free` |
| `ollama` | none, runs locally (https://ollama.com) | `llama3.2` |

Free tiers are rate-limited, and the models on offer change over time. If a default model is retired, set `LLM_MODEL`.

### Setup

```bash
cp .env.example .env      # then set LLM_PROVIDER and LLM_API_KEY
```

### Use

```bash
python -m llm.client "Explain recursion in one sentence"   # one-shot
python -m llm.client                                       # interactive chat
```

```python
from llm.client import LLM

llm = LLM()                       # reads .env / environment
print(llm.ask("Hello!", system="You are concise."))

llm = LLM(provider="gemini", api_key="...")   # or configure directly
```
