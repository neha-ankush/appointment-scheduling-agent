import requests
from typing import List
# This is a client wrapper for the mock calendly endpoints.
BASE = "http://localhost:8000/api/calendly"

def get_availability(date: str, appointment_type: str = 'consultation'):
    resp = requests.get(f"{BASE}/availability", params={"date": date, "appointment_type": appointment_type})
    return resp.json()
