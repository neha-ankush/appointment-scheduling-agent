import requests
BASE = "http://localhost:8000/api/calendly"

def book_appointment(appointment_type, date, start_time, patient, reason=None):
    body = {
        "appointment_type": appointment_type,
        "date": date,
        "start_time": start_time,
        "patient": patient,
        "reason": reason
    }
    resp = requests.post(f"{BASE}/book", json=body)
    return resp.json()
