# Arms and reasoning settings

Reasoning tokens as returned by the API (absent for local Ollama arms).

| arm | model | served_by | reasoning | episodes | mean_reasoning_tokens |
|---|---|---|---|---|---|
| L-Q9 | qwen3.5:9b | Ollama, local | off | 900 | – |
| L-G4 | gemma4:e4b | Ollama, local | off | 900 | – |
| A-HK | anthropic/claude-haiku-5.5 | OpenRouter | off (reasoning.enabled=false) | 900 | 0.000 |
| A-GL | openai/gpt-6-luna | OpenRouter | off (reasoning.enabled=false) | 900 | 0.000 |
| L-Q4 | qwen3.5:4b | Ollama, local | off | 900 | – |
| L-Q2 | qwen3.5:2b | Ollama, local | off | 899 | – |
| O-Q9-off | qwen/qwen3.5-9b | OpenRouter, primeintellect/bf16 | off | 900 | 0.000 |
| O-Q9-on | qwen/qwen3.5-9b | OpenRouter, primeintellect/bf16 | on | 900 | 345.486 |
