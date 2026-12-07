# Jagent

Jared's AI Agent system.

**System still under development, not ready for use.**

Have there been a million of them? Of course! Can there be a million-and-one? I hope so!

Meant to be a lightweight means for lower-end models to run locally while still supporting tooling, primarily supporting models through the Ollama API but with room to expand. Additional support added for OpenAI API.

## Setup

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements.txt
```

## Configuration


### Ollama Model Configuration

```json
{
  "name":"gemma4:12b",
  "host":"http://localhost:11434",
  "parameters":{ "temperature":0.7 }
}
```

Specifications in development for adequate configuration rules.
