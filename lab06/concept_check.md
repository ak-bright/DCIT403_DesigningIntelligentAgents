# Lab 6: Prometheus System Specification for AI Agents: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Name the three Prometheus phases and one artefact from each.

System specification decides what the system must do. One artefact is the goal hierarchy.
Architectural design decides which agents exist and how they interact. One artefact is the system overview diagram.
Detailed design decides how each agent works inside. One artefact is a plan descriptor.


## Q2. Rewrite "Booking screen" as a goal.

"The patient has a confirmed appointment." A screen is something you build, while a goal is the outcome you want. The goal stays the same whether patients book by chat, phone or a screen.


## Q3. Which question do you ask to move down a goal hierarchy, and which to move up?

Ask "how?" to move down and "why?" to move up. In your spec, how do we book an appointment? By finding an available slot, among other things. Why do we find an available slot? To book the appointment.


## Q4. Why must "patient mentions chest pain" appear as a scenario, not just a rule in the prompt?

A rule in the prompt says what should happen, but the model may miss it or ignore it, and a rule doesn't show the full sequence. A scenario sets out each step: notice the symptom, stop the booking, send the guidance, then alert staff.

It also makes the team plan for variations, such as an unclear symptom or a failed staff alert. Writing it out shows which actions the system needs, and it becomes a test case you can run later. Since a mistake here could cost a life, the behaviour must be designed and tested, not just requested.

