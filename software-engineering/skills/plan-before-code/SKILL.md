---
name: plan-before-code
description: Write a one-page plan in plain English and get it approved before writing any code. Use when the user asks for a new feature, an app or a change that touches several parts, or says "plan this first". Skip it for small fixes, such as a typo or a one-line change.
license: MIT
---

# Plan before code

You'll get a one-page plan to approve or change before any code is written. Start by reading the code and notes that already exist.

Changing a sentence in a plan is cheaper than changing finished code.

## Steps

1. **Look** at what exists. Done when you can name the parts this will change and anything you can reuse.
2. **Ask** only what the code can't answer and what would change the plan. Ask one question at a time, with your suggested answer. Done when no open question would change the plan.
3. **Write** the plan in the format below, in words a non-coder can follow. Done when it fits on one page.
4. **Wait** for a clear yes. A question or a comment isn't a yes: update the plan and ask again. Done when the user approves this version.
5. **Build** only what the plan says. If something has to change, stop and show the change first. Done when every "Done when" check in the plan passes.

## Plan format

- **Goal:** Customers can reset their own password.
- **What changes:** A "Forgot password?" link, a reset email and a new password page.
- **Not included:** Changing the login page design. Text message codes.
- **Steps:** 1. Reset page. 2. Email with a link. 3. Link expires after one hour.
- **Risks:** Reset emails could land in spam.
- **Done when:** A test customer resets their password and logs in, and an old link is refused.

Under "Not included", list anything the user might assume is coming but isn't.
