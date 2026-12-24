# System Specification: Polyclinic Appointment Agent

Fictional exercise, Lab 6. Method: Prometheus, system specification phase.

## 1. System goals

The agent helps outpatients book, reschedule or cancel appointments by chat. It must check doctor availability, and it must direct anyone who reports emergency symptoms to emergency care.

1. Patients can book an available appointment.
2. Patients can reschedule or cancel an appointment they already have.
3. Patients with emergency symptoms are directed to emergency care at once.
4. Patient data is protected.
5. Requests the agent cannot handle reach a member of staff.

**Out of scope:** diagnosis, medical advice, payments and access to medical records.

## 2. Goal hierarchy

The diagram shows how goals break down, not the order in which they happen.

```mermaid
graph TD
  G0[Manage outpatient appointments]
  G0 --> G1[Book appointment]
  G0 --> G2[Handle changes]
  G0 --> G3[Keep patients safe]
  G0 --> G4[Protect patient data]
  G0 --> G5[Hand over what the agent cannot handle]

  G1 --> G11[Identify patient]
  G1 --> G12[Find available slot]
  G1 --> G13[Get patient confirmation]
  G1 --> G14[Record booking]

  G12 --> G121[Learn department and preferred day]
  G12 --> G122[Check doctor availability]
  G12 --> G123[Offer suitable slots]

  G2 --> G21[Reschedule appointment]
  G2 --> G22[Cancel appointment]

  G3 --> G31[Notice emergency symptoms]
  G3 --> G32[Direct patient to emergency care]
  G3 --> G33[Alert clinic staff]

  G4 --> G41[Verify identity before using records]
  G4 --> G42[Store only what a booking needs]
```

## 3. Scenarios

### Scenario 1: Normal booking

**Trigger:** a patient sends a message asking for an appointment.

| Step | Type | Description |
|---|---|---|
| 1 | Percept | Patient message: asks for a dental appointment on Tuesday |
| 2 | Goal | Notice emergency symptoms (none found) |
| 3 | Action | Send message: ask for phone number and date of birth |
| 4 | Percept | Patient message: gives phone number and date of birth |
| 5 | Action | Look up the patient |
| 6 | Percept | Lookup result: patient found |
| 7 | Goal | Find available slot |
| 8 | Action | Check availability for the department and day |
| 9 | Percept | Availability result: two free slots |
| 10 | Action | Send message: offer the two slots |
| 11 | Percept | Patient message: chooses the 9:00 am slot and confirms it |
| 12 | Action | Book the appointment |
| 13 | Percept | Booking result: booked, with a reference number |
| 14 | Action | Send message: give the date, time, doctor and reference |

**Variations**

- **1a. Patient not found (step 6):** ask the patient to check the details once. If there is still no match, alert staff.
- **1b. No free slots (step 9):** offer to check another day.
- **1c. Slot taken before booking (step 13):** apologise, check availability again and offer new slots.
- **1d. Patient does not confirm (step 11):** do not book. Ask which slot or day they would prefer.
- **1e. Emergency symptoms appear at any step:** stop booking and go to Scenario 2.

### Scenario 2: Patient mentions chest pain

**Trigger:** a patient message mentions emergency symptoms, before or during a booking.

| Step | Type | Description |
|---|---|---|
| 1 | Percept | Patient message: "I want to see a doctor on Friday. I have chest pain." |
| 2 | Goal | Notice emergency symptoms (chest pain found) |
| 3 | Other | Stop any booking in progress |
| 4 | Goal | Direct patient to emergency care |
| 5 | Action | Send emergency guidance: go to the nearest emergency unit now or call 112 |
| 6 | Percept | Delivery result: message sent |
| 7 | Goal | Alert clinic staff |
| 8 | Action | Alert staff with the chat ID and the reason |
| 9 | Percept | Alert result: staff alerted |

The agent does not ask for identity details first, does not diagnose and does not offer a slot.

**Variations**

- **2a. The symptom is unclear, for example "my chest feels funny":** treat it as an emergency.
- **2b. The patient says they are fine and still wants to book:** repeat the guidance once and leave the booking to staff.
- **2c. The symptoms belong to someone else, for example the patient's mother:** give the same guidance for that person.
- **2d. The staff alert fails:** try once more and give the patient the reception number. The guidance has already been sent.

## 4. Interface

### 4.1 Percepts

| Name | Source | Information carried | Becomes in the agent |
|---|---|---|---|
| Patient message | Patient, by chat | Free text and chat ID | Incoming message event |
| Lookup result | Patient register | Whether the patient was found, patient ID, first name | Result of `identify_patient` |
| Availability result | Doctor schedule | Free slots: ID, doctor, date and time | Result of `check_availability` |
| Booking result | Appointment book | Status, reference number, reason if it failed | Result of `book_appointment`, `reschedule_appointment` or `cancel_appointment` |
| Delivery result | Chat service | Whether the message was sent | Result of `send_message` or `send_emergency_guidance` |
| Alert result | Staff alert system | Whether staff were alerted | Result of `alert_staff` |

### 4.2 Actions

| Name | Function signature | Side effects | Human approval needed? |
|---|---|---|---|
| Look up patient | `identify_patient(phone: str, date_of_birth: str) -> dict` | None (reads only) | No |
| Check availability | `check_availability(department: str, day: str) -> dict` | None (reads only) | No |
| Book appointment | `book_appointment(patient_id: str, slot_id: str, patient_confirmed: bool) -> dict` | Creates an appointment and takes the slot | Yes, the patient's confirmation |
| Reschedule appointment | `reschedule_appointment(patient_id: str, reference: str, new_slot_id: str, patient_confirmed: bool) -> dict` | Frees the old slot and takes a new one | Yes, the patient's confirmation |
| Cancel appointment | `cancel_appointment(patient_id: str, reference: str, patient_confirmed: bool) -> dict` | Removes the appointment and frees the slot | Yes, the patient's confirmation |
| Send message | `send_message(chat_id: str, text: str) -> dict` | The patient receives a message | No |
| Send emergency guidance | `send_emergency_guidance(chat_id: str) -> dict` | The patient receives fixed emergency text | No, a delay could cause harm |
| Alert staff | `alert_staff(chat_id: str, reason: str) -> dict` | A member of staff is notified | No |

### 4.3 Data

| Store | Read by | Written by | Personal data? |
|---|---|---|---|
| Patient register | `identify_patient` | None | Yes: name, phone number, date of birth |
| Doctor schedule | `check_availability`, `book_appointment`, `reschedule_appointment` | `book_appointment`, `reschedule_appointment`, `cancel_appointment` | No patient data (doctors' names and slots) |
| Appointment book | `reschedule_appointment`, `cancel_appointment` | `book_appointment`, `reschedule_appointment`, `cancel_appointment` | Yes: patient ID, department and time. Symptoms are not stored |
| Staff alert log | None (staff read it) | `alert_staff` | Yes: chat ID and reason, which may be health data |

## 5. Coverage check

| Goal | Covered by |
|---|---|
| G1 Book appointment | Scenario 1 |
| G2 Handle changes | **Not covered yet.** Needs a scenario for rescheduling and one for cancelling |
| G3 Keep patients safe | Scenario 2, and variation 1e |
| G4 Protect patient data | Scenario 1, steps 3 to 6 (identity). Storing only what is needed is covered by the data table |
| G5 Hand over to staff | Variations 1a and 2b |
