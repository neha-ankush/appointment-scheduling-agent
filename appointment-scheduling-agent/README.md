# Appointment Scheduling Agent (Backend)

**Overview**
A FastAPI backend that implements an intelligent conversational scheduling agent with:
- Mock Calendly API endpoints for availability & booking
- Simple RAG (FAQ) retrieval using local JSON + naive similarity
- Integration hook for an LLM (OpenAI by default)
- Tools for availability and booking logic

**Tech Stack**
- Backend: FastAPI (Python 3.10+)
- LLM: OpenAI (configurable via .env). You may substitute other LLMs; see code comments.
- Vector DB: ChromaDB (optional, placeholder). Current implementation uses a simple local JSON retrieval for FAQs; scaffold for ChromaDB is included.
- Calendar API: Mock Calendly API provided in `/api/calendly` endpoints.

**How to run (development)**
1. Create a Python venv (recommended)
   ```bash
   python -m venv .venv
   source .venv/bin/activate    # Linux/macOS
   .venv\Scripts\activate     # Windows Powershell
   pip install -r requirements.txt
   cp .env.example .env
   # Edit .env with your OPENAI_API_KEY if you want real LLM calls
   uvicorn backend.main:app --reload --port 8000
   ```
2. API endpoints:
   - `GET /api/calendly/availability?date=YYYY-MM-DD&appointment_type=consultation`
   - `POST /api/calendly/book` - book an appointment (see example body in repo)
   - `POST /api/chat` - simple chat endpoint that routes between scheduling and FAQ.

**Project Structure**
See the `appointment-scheduling-agent/` root. Key folders:
- `backend/` - FastAPI app and agent code
- `data/` - clinic_info.json & doctor_schedule.json
- `tests/` - example test agent

**Notes**
- This is a scaffold intended to be runnable locally. RAG is implemented with a simple retriever; swapping in ChromaDB or Pinecone is straightforward.
- LLM calls are behind a wrapper (`backend/agent/llm_client.py`) — change provider there.

