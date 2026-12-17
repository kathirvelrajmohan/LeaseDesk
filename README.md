# PropAssist

An AI assistant for property managers: it triages tenant maintenance requests
and answers tenancy questions from official documents. Built as a learning
project, using only public documents and fake data.

## Requirements
- Python 3.14 (see `.python-version`)
- [uv](https://docs.astral.sh/uv/) for project management

## Setup
1. Create a Gemini API key in Google AI Studio.
2. Store it as a Codespaces secret named `GEMINI_API_KEY`. Never commit it to git.
3. Install the project in editable mode: `python -m pip install -e .`

## Status
M0 (setup and LLM adapter) done. Next: maintenance triage.