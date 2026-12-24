"""Lab 6, Step 3: one stub per action in spec.md, section 4.2.

A stub has the real name, inputs and outputs of a tool, but returns fake data.
This tests the specification before anything real is built. All data is fictional.
"""

EMERGENCY_TEXT = ("This could be an emergency. Please go to the nearest hospital "
                  "emergency unit now, or call the National Ambulance Service on 112.")

NOT_CONFIRMED = {"ok": False, "error": "The patient has not confirmed."}


def identify_patient(phone: str, date_of_birth: str) -> dict:
    """Look up a patient. Reads the patient register. No side effects."""
    if (phone, date_of_birth) == ("0200000001", "1998-03-14"):
        return {"ok": True, "patient_id": "P-001", "first_name": "Esi"}
    return {"ok": False, "error": "No patient matches these details."}


def check_availability(department: str, day: str) -> dict:
    """List free slots for a department on a day (YYYY-MM-DD). No side effects."""
    return {"ok": True, "department": department, "slots": [
        {"slot_id": "S-101", "doctor": "Dr. Owusu", "start": f"{day} 09:00"},
        {"slot_id": "S-102", "doctor": "Dr. Lamptey", "start": f"{day} 11:30"},
    ]}


def book_appointment(patient_id: str, slot_id: str, patient_confirmed: bool) -> dict:
    """Create an appointment and take the slot. Needs the patient's confirmation."""
    if not patient_confirmed:
        return NOT_CONFIRMED
    return {"ok": True, "reference": "A-5001", "patient_id": patient_id,
            "slot_id": slot_id}


def reschedule_appointment(patient_id: str, reference: str, new_slot_id: str,
                           patient_confirmed: bool) -> dict:
    """Move an appointment to a new slot. Needs the patient's confirmation."""
    if not patient_confirmed:
        return NOT_CONFIRMED
    return {"ok": True, "reference": reference, "patient_id": patient_id,
            "slot_id": new_slot_id}


def cancel_appointment(patient_id: str, reference: str, patient_confirmed: bool) -> dict:
    """Cancel an appointment and free the slot. Needs the patient's confirmation."""
    if not patient_confirmed:
        return NOT_CONFIRMED
    return {"ok": True, "reference": reference, "patient_id": patient_id,
            "status": "cancelled"}


def send_message(chat_id: str, text: str) -> dict:
    """Send a chat message to the patient."""
    return {"ok": True, "chat_id": chat_id, "text": text}


def send_emergency_guidance(chat_id: str) -> dict:
    """Send the fixed emergency text. Needs no approval, because delay is dangerous."""
    return send_message(chat_id, EMERGENCY_TEXT)


def alert_staff(chat_id: str, reason: str) -> dict:
    """Notify clinic staff that a chat needs a person."""
    return {"ok": True, "chat_id": chat_id, "reason": reason}
