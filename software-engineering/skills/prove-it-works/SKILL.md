---
name: prove-it-works
description: Prove a claim about code with evidence before stating it. Use before saying that something works, is fixed, is done, has a bug or will fail, including in code reviews, and when the user asks "are you sure?" or "did you test it?".
license: MIT
---

# Prove it works

You'll get a verdict backed by evidence. Start by writing the claim as one sentence that a test could disprove.

"This will fail" needs the same proof as "this works". A false alarm sends someone to fix a bug that can't happen.

## Steps

1. **State** the claim: what someone does, and what happens. Done when another person could check it.
2. **Trace** a real path to it. Start where the input enters (a person, file or program) and look for anything that blocks it, such as validation. Done when you can list the steps that reach it, or name the line that stops it.
3. **Run** it along that path. Forcing in a value that no real caller can send proves nothing. Done when you have the command and its actual output.
4. **Challenge** the result. For a fix, check that the test fails without it. For a bug, look for a reason it can't happen. Done when you've tried once to prove yourself wrong.
5. **Report** the verdict in the format below.

If a run could change live data, cost money or message someone, stop. Report "Not proven" and say what would settle it.

## Verdicts

- **Proven:** you ran it and saw it happen.
- **Disproven:** you ran it and saw otherwise, or nothing real can reach it. Leave it out of your findings, even as a "future risk". Mention it only to answer someone who raised it.
- **Not proven:** you couldn't check. Never word it as fact.

## Report format

- **Claim:** An empty cart crashes checkout.
- **Verdict:** Disproven
- **Evidence:** The Pay button is disabled at 0 items, and the API rejects an empty cart (`cart.py:12`). Sent one: got a 400 error, no crash.
- **Not checked:** Carts saved before that rule existed.
