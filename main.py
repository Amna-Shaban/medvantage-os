from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import time

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MOCK_DATABASE = []
ACTIVE_LOCKS = set()

# Upgraded schema to validate incoming numerical vitals
class TriageInput(BaseModel):
    symptom_text: str
    heart_rate: int
    temperature: float

class BookingInput(BaseModel):
    patient_id: str
    doctor_id: str
    slot_time: str

@app.post("/api/triage")
def evaluate_triage(data: TriageInput):
    text = data.symptom_text.lower()
    
    # Advanced evaluation: High heart rate or extreme temperature overrides keywords!
    if "chest pain" in text or "breath" in text or "breathing" in text or "stroke" in text or data.heart_rate >= 130:
        priority = 1
        dept = "Critical Emergency Room"
    elif "fever" in text or "fracture" in text or data.temperature >= 102.0:
        priority = 2
        dept = "Urgent Care Clinic"
    else:
        priority = 3
        dept = "General Practitioner"
        
    return {"priority_level": priority, "assigned_department": dept}

@app.post("/api/book")
def book_appointment(data: BookingInput):
    lock_key = f"{data.doctor_id}:{data.slot_time}"
    
    if lock_key in ACTIVE_LOCKS:
        return {"success": False, "error": "Concurrency Lock! This slot is actively being processed."}
        
    ACTIVE_LOCKS.add(lock_key)
    
    try:
        for appointment in MOCK_DATABASE:
            if appointment["doctor_id"] == data.doctor_id and appointment["slot_time"] == data.slot_time:
                return {"success": False, "error": "Double-Booking Error! This slot is already taken."}
        
        new_booking = {
            "patient_id": data.patient_id,
            "doctor_id": data.doctor_id,
            "slot_time": data.slot_time,
            "timestamp": time.time()
        }
        MOCK_DATABASE.append(new_booking)
        return {"success": True, "message": "Slot secured successfully!", "booking": new_booking}
    finally:
        ACTIVE_LOCKS.remove(lock_key)