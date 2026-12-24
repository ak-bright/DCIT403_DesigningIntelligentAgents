# Lab 5: Beliefs and Memory: Retrieval (RAG): Concept Check

Answer in your own words before the Wednesday session (independent work). Your answers feed Section 2 of your lab report (Concept and classical root).

## Q1. Name the three sources of an LLM agent's beliefs and say which one can be wrong without anyone noticing.

The first is what the model learned in training. The second is the current conversation, which is its short-term memory. The third is what it looks up or stored earlier, meaning retrieved documents and long-term memory.

The one that can be wrong without anyone noticing is training. It's fixed, may be out of date, and has no source attached, so a wrong answer sounds as confident as a right one. A retrieved document can also be wrong or outdated, but its citation lets someone check it.


## Q2. Why do we use overlap when splitting text into chunks?

Splitting by character count can cut a sentence or idea in half. With overlap, the end of one chunk is repeated at the start of the next, so text near the cut is more likely to appear whole in at least one of them. It doesn't fix everything: in your opening hours file, the second chunk still lost its "Laboratory" heading.


## Q3. The agent answers "The lab opens at 7am on Saturday" but no document says so. What is this failure called, and name two ways to reduce it.

This is a hallucination, also called an ungrounded answer. Your documents show how it could happen: the lab does open at 7:00am, but only from Monday to Friday. On Saturday it opens at 8:00am.

Two ways to reduce it are:

Tell the model to answer only from the retrieved text, cite its source, and refuse when the answer isn't there.
Improve retrieval, for example by keeping each heading with its section, so the model gets clear and complete information.


## Q4. Why must "What about Sunday?" be rewritten before retrieval?

Retrieval compares the meaning of the question with the stored chunks, and it can't see the conversation. "What about Sunday?" doesn't mention the lab, so it could match the OPD or pharmacy hours instead. Rewriting it as "What time does the lab open on Sunday?" adds the missing topic, so the search can find the right chunk.

