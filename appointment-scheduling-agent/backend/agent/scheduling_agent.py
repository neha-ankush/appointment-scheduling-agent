import json, os, datetime
from backend.rag.faq_rag import FAQRetriever

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")
FAQ = FAQRetriever(os.path.join(DATA_DIR, "clinic_info.json"))

class SchedulingAgent:
    def __init__(self):
        # session state could be stored in-memory for demo
        self.sessions = {}

    def handle_message(self, message: str, session_id: str = None):
        """Simple router: if message contains 'insurance' or other FAQ keywords -> RAG; else scheduling flow demo."""
        text = message.lower()
        # Very naive detection
        faq_keywords = ['insurance','parking','hours','covid','cancel','cancellation','payment','insurance']
        if any(k in text for k in faq_keywords) or text.strip().endswith('?'):
            answer = FAQ.get_answer(message)
            return {"reply": answer, "action": None}
        # scheduling intents (very naive)
        if 'book' in text or 'appointment' in text or 'see the doctor' in text:
            # begin booking flow
            return {"reply": "Sure — what date would you prefer? (e.g. 2025-12-20)", "action": {"next": "ask_date"}}
        # fallback
        return {"reply": "I can help with scheduling appointments and answering clinic FAQs. How can I help?", "action": None}
