# Lab 2: Architectures: A ReAct Agent From Scratch: Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Classify a thermostat, a chess engine and a ReAct agent as reactive, deliberative or hybrid, with one reason each.

Thermostat: reactive. It maps the current temperature straight to an action (too cold, heat on), with no planning.
Chess engine: deliberative. It keeps a model of the board and searches possible future moves before choosing one.
ReAct agent: hybrid. Its Thoughts plan across steps (deliberative), while each new step responds to the latest Observation (reactive).


## Q2. In the trace above, which lines are percepts, and which are actions?

Percepts: the trader's question, Observation: 1025 and Observation: 175. This is information coming in from the environment.
Actions: the two calculator calls and finish, each with its Action Input.
Neither: the Thought lines. They are internal reasoning.


## Q3. Why do we pass `stop=["Observation:"]` when calling the model?

The model generates text, so after writing an action it could carry on and invent the result itself. The stop sequence ends its reply before that point. Our code then runs the real tool and adds the true Observation, so the agent reasons from real results.


## Q4. Map the trace above to the BDI terms belief, desire and intention.

Beliefs: what the agent holds true: the budget of 1,200, the prices and quantities, then the cost of 1,025 and the remainder of 175. These grow with each Observation.
Desire: the goal, which is to tell the trader how much money will be left.
Intention: the plan it commits to: work out the total cost, then subtract it from the budget. Each calculator call carries out one step.

