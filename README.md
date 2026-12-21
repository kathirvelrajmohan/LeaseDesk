cat > README.md << 'EOF'
# LeaseDesk

An AI service for a leasing company's back office. It extracts structured data
from lease and quotation documents, answers contract questions with citations,
and performs actions in a Spring Boot system (such as drafting a quotation or
looking up a payment schedule) only after a human confirms. Built as a learning
project for a fictional company, using only public documents and fake data.

## Requirements
- Python 3.14 (see `.python-version`)
- [uv](https://docs.astral.sh/uv/) for project management

## Setup
1. Create a Gemini API key in Google AI Studio.
2. Store it as a Codespaces secret named `GEMINI_API_KEY`. Never commit it to git.
3. Install the project in editable mode: `python -m pip install -e .`

## Configuration
| Variable | Required | Default | Purpose |
|---|---|---|---|
| `GEMINI_API_KEY` | yes | none | API key. The app fails at startup if it is missing or empty. |
| `LLM_MODEL` | no | `gemini-3.5-flash-lite` | Model ID used for all LLM calls. |

All LLM calls go through one adapter class (`src/leasedesk/llm.py`), so the
provider can be swapped in a single file.

## Status
M0 (setup and LLM adapter) done. Next: M1, extracting a structured record
from a messy quotation email.
EOF