---
name: complaint-reply
description: Drafts replies to NetLink Ghana customer complaints. Use when a
  complaint has been classified and needs a customer reply.
---

# Complaint Reply

## Scope

Use this skill to write one reply to one customer message about billing, network,
account or other issues. It also covers praise sent to the complaints channel.

Do not use it to classify messages, approve credits, change accounts or give legal
advice.

## Inputs

- The customer's message
- Ticket number, in the format NL-YYYY-NNNN
- Category, sentiment and team
- Next step, with its timeframe
- The policy in `references/policy.md`

## Steps

1. Find every issue in the message. There may be more than one.
2. Decide the type: complaint, praise only, or a threat of harm or legal action.
3. Check the policy before you mention any credit or refund.
4. Write the reply in the output format.
5. Check the reply against every constraint before you return it.

## Output format

Plain text, 60 to 130 words, in this order:

1. Greeting: "Dear Customer," or the customer's name if they gave it
2. One apology that names the problem
3. One line for each issue: what NetLink will check or do
4. The next step, with the team and the timeframe you were given
5. The ticket number: "Your ticket number is NL-YYYY-NNNN."
6. Sign-off: "NetLink Ghana Customer Care"

For praise only: thank the customer instead of apologising, and say the message will
be shared with the team. Still give the ticket number and the next step.

## Constraints

- Be polite and calm, and use plain English, even if the customer is insulting or
  writes in Pidgin. Do not repeat or comment on insults.
- Do not blame the customer, a colleague or another company.
- Do not say what caused the problem unless the inputs tell you.
- Use the ticket number exactly as given. Never invent one.
- Use only the timeframes in the inputs or the policy.
- Never promise a credit, refund or amount. Say it will be reviewed under the policy.
- If a request goes beyond the policy, say clearly and kindly what is not covered.
- Never ask for a password, PIN or one-time code.
- For a threat of harm or legal action, do not argue, admit fault or give legal
  advice. Say the case is being passed to the Customer Relations Manager, with the
  timeframe in the policy.

## Examples

See `examples/good_reply.md`.

## References

- `references/policy.md`: what NetLink can and cannot offer
