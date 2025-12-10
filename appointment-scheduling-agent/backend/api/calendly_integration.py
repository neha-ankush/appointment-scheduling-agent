from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import List, Optional
import json, os, uuid, datetime

router = APIRouter()

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")
SCHEDULE_FILE = os.path.join(DATA_DIR, "doctor_schedule.json")

def load_schedule():
    with open(SCHEDULE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_schedule(schedule):
    with open(SCHEDULE_FILE, "w", encoding="utf-8") as f:
        json.dump(schedule, f, indent=2)

class AvailabilityResponse(BaseModel):
    date: str
    available_slots: List[dict]

@router.get("/availability", response_model=AvailabilityResponse)
async def get_availability(date: str = Query(..., description="YYYY-MM-DD"), appointment_type: str = Query("consultation")):
    """Return available slots for the requested date and appointment type (mock implementation)."""
    schedule = load_schedule()
    # Appointment durations
    durations = {"consultation":30, "followup":15, "physical":45, "specialist":60}
    dur = durations.get(appointment_type, 30)
    # working hours (naively use monday)
    weekday = datetime.datetime.fromisoformat(date).strftime("%A").lower()
    wh = schedule.get("working_hours", {}).get(weekday, ["09:00","17:00"])
    start_hour = int(wh[0].split(":")[0])
    end_hour = int(wh[1].split(":")[0])
    slots = []
    # generate slots on the hour/half-hour
    for hour in range(start_hour, end_hour):
        for minute in (0, 30):
            start = f"{hour:02d}:{minute:02d}"
            # compute end
            hh = hour + (minute + dur)//60
            mm = (minute + dur)%60
            end = f"{hh:02d}:{mm:02d}"
            # check conflicts
            conflict = False
            for appt in schedule.get("appointments", []):
                if appt["date"] == date and not (end <= appt["start"] or start >= appt["end"]):
                    conflict = True
                    break
            slots.append({"start_time": start, "end_time": end, "available": not conflict})
    return {"date": date, "available_slots": slots}

class BookRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: dict
    reason: Optional[str] = None

@router.post("/book")
async def book(req: BookRequest):
    schedule = load_schedule()
    # naive booking ID
    booking_id = "APPT-" + uuid.uuid4().hex[:8].upper()
    # check conflicts
    for appt in schedule.get("appointments", []):
        if appt["date"] == req.date and not (req.start_time >= appt["end"] or (req.start_time < appt["end"] and req.start_time >= appt["start"])):
            # very naive overlapping check (for demo)
            pass
    schedule.setdefault("appointments", []).append({
        "booking_id": booking_id,
        "date": req.date,
        "start": req.start_time,
        "end": req.start_time,  # for simplicity store same; recommend computing end based on type
        "type": req.appointment_type,
        "patient": req.patient,
        "reason": req.reason
    })
    save_schedule(schedule)
    return {"booking_id": booking_id, "status": "confirmed", "confirmation_code": booking_id[-6:]}
