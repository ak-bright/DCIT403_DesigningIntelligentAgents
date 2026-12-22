# Lab 1: Agents Then and Now: PEAS and Your First LLM Call: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Give the PEAS description of a self-checkout machine at a supermarket.

Performance:	Correct total, every item scanned and paid for, short waiting time, few calls for staff help
Environment:	Customers, their items and bags, the price database, the payment network, supermarket staff
Actuators:	Screen, speaker, receipt printer, card terminal, change dispenser, staff alert light
Sensors:	Barcode scanner, weighing scale, touchscreen, card reader, cash and coin acceptor

## Q2. Is the Campus Info Bot's environment episodic or sequential? Justify your answer using what the bot needs to remember.
Sequential, because earlier turns affect later answers. If a student asks "Where is academic advising?" and then "Which days is that?", the bot must remember that "that" means advising. In an episodic environment, each question would stand alone. This is why campus_bot.py sends the whole history each turn.


## Q3. Which part of an LLM agent plays the role of the percept sequence?
The messages list sent to the model on each turn. It holds what the agent has perceived so far: the user's messages and, in later labs, tool results. It also holds the system prompt and the bot's own replies, which strictly aren't percepts.


## Q4. An agent gives a wrong office location because its facts block was out of date. Was it irrational? Explain.
No, not for that reason alone. A rational agent picks the action expected to do best given its percepts and built-in knowledge. The facts block was the best information it had, so using it was rational even though the answer was wrong. Rational doesn't mean all-knowing. The fault is in the outdated facts, and the fix is to update facts.md. It would be irrational if it had been told the new location and ignored it.

