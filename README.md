<<<<<<< HEAD
# CHAI Voice

**Offline-First Voice-Enabled Health Worker Assistant**

CHAI Voice is an AI-powered decision-support prototype designed to help frontline community health workers access trusted clinical guidance and operational intelligence in resource-constrained environments.

## Core capabilities

- **Clinical RAG:** Evidence-grounded answers from approved clinical guidelines.
- **Voice AI:** Speech-to-text and text-to-speech.
- **Agentic workflows:** Intent routing, tool calling and workflow orchestration.
- **Operational intelligence:** Natural-language SQL queries, facility analytics and stockout risk identification.
- **Offline-first:** Local knowledge retrieval and application caching.
- **AI safety:** Clinical escalation, guardrails and evidence validation.
- **Evaluation:** Retrieval quality, answer faithfulness, safety, latency and cost monitoring.

## Architecture

- Frontend: React, TypeScript and PWA.
- Backend: Python and FastAPI.
- LLM: OpenAI Responses API.
- Local LLM experiments: Ollama.
- RAG: Custom Python pipeline and FAISS.
- Embeddings: Sentence Transformers.
- Speech recognition: faster-whisper.
- Speech synthesis: Piper.
- Database: SQLite.
- Deployment: Render.

## Project status

Day 1: Application foundation and API integration.

Clinical guidance and operational analytics are not yet activated.

## Development setup

### Backend

```bash
cd backend

python3.12.16 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend

npm install
npm run dev
```

### Tests

```bash
cd backend
PYTHONPATH=. pytest -v
```

## Safety statement

CHAI Voice is an experimental decision-support prototype. It is not a diagnostic system, does not replace qualified clinicians and must not be used to make independent patient-care decisions.

Clinical knowledge sources must be validated before activation.
=======
# chai_voice_ai_assistant
CHAI Voice AI Assistant is an AI-powered decision-support prototype designed to help frontline community health workers access trusted clinical guidance and operational intelligence in resource-constrained environments.
>>>>>>> a9a35a5daab0049a579b7a06646abfd16213dcc1
