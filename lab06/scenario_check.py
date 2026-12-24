"""Lab 6, Step 3: walk through Scenario 1 (normal booking) using the stubs.

Run from the lab06 folder:  python scenario_check.py

There is no model here. The steps are fixed, so this checks the specification:
does each action return what the next step needs?
"""
import tools_stub as tools

CHAT = "chat-01"
step_number = 0


def step(kind, text):
    """Print one numbered step with its Prometheus label."""
    global step_number
    step_number += 1
    print(f"{step_number:>2}. {kind:<8} {text}")


def act(text, result):
    """Print an action, and stop if its stub reports a failure."""
    step("Action", text)
    if not result["ok"]:
        raise SystemExit(f"Scenario stopped at step {step_number}: {result['error']}")
    return result


def main():
    print("Scenario 1: Normal booking\n")

    step("Percept", "Patient: Good morning. I need a dental appointment on Tuesday.")
    step("Goal", "Notice emergency symptoms: none found")

    ask = "Please send your phone number and date of birth."
    act(f"send_message: {ask}", tools.send_message(CHAT, ask))
    phone, birth = "0200000001", "1998-03-14"
    step("Percept", f"Patient: {phone}, {birth}")

    patient = act("identify_patient", tools.identify_patient(phone, birth))
    step("Percept", f"Found {patient['first_name']}, {patient['patient_id']}")

    step("Goal", "Find available slot")
    day = "2027-01-12"  # a Tuesday
    found = act(f"check_availability: Dental, {day}",
                tools.check_availability("Dental", day))
    slots = found["slots"]
    step("Percept", f"{len(slots)} free slots")

    offer = "We have " + " or ".join(f"{s['start']} with {s['doctor']}" for s in slots)
    act(f"send_message: {offer}", tools.send_message(CHAT, offer))
    chosen = slots[0]
    step("Percept", f"Patient: Yes, please book {chosen['start']}.")

    booking = act(f"book_appointment: {chosen['slot_id']}",
                  tools.book_appointment(patient["patient_id"], chosen["slot_id"],
                                         patient_confirmed=True))
    step("Percept", f"Booked, reference {booking['reference']}")

    done = (f"You are booked with {chosen['doctor']} on {chosen['start']}. "
            f"Your reference is {booking['reference']}.")
    act(f"send_message: {done}", tools.send_message(CHAT, done))

    print("\nScenario 1 completed.")


if __name__ == "__main__":
    main()
