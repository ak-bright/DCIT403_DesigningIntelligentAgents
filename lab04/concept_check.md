# Lab 4: Defined Workflows and Reusable Agent Skills (SKILL.md): Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. A bank wants every loan enquiry classified as personal, business or mortgage and answered by a specialist template. Which pattern is this? Workflow or agent?

This is routing, and it's a workflow. A classifier sends each enquiry down one of three fixed paths. The model picks the label, but the designer has already decided which paths exist and what happens on each. In an agent, the model would decide the next step itself.


## Q2. Name the five workflow patterns and give a one-line Ghanaian business example of each.

1. Prompt chaining:	One call's output feeds the next - 	A Makola trader's notes become a product description, which is then translated into Twi
2. Routing:	Classify, then send to a specialist path - 	A telecom sorts messages into mobile money, data or SIM issues
3. Parallelisation:	Independent steps run together, then combine -	A hotel in Accra checks each review for topic and sentiment at once
4. Orchestrator-worker:	One call splits the task and gives parts to workers -	A tour company's planner hands transport, hotels and sites for a Cape Coast trip to separate workers
5. Evaluator-optimizer:	One call writes, another checks, then it's revised up to a limit -	A cocoa exporter's buyer email is drafted, checked and revised



## Q3. Why is the `description` field the most important line in a SKILL.md?

It's how a system decides whether to load the skill. If it's vague, the skill may never be used, or may be used for the wrong task, however good the rest is. A good description says what the skill does and when to use it.


## Q4. Should "look up a customer's balance" be a skill or a tool? Why?

A tool, because it has to fetch live data from the bank's system. A skill only gives instructions, so it can't look anything up. A skill could still help with explaining the balance politely and consistently once the tool has returned it.

