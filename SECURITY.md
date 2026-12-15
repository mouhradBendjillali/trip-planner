# Security Policy

## Reporting a vulnerability

Do not open a public issue for a security problem. Use **Security → Report a vulnerability** on this repository (GitHub private vulnerability reporting). You will get an answer within a few days.

## What counts

- A skill or script that could leak a user's data, credentials or cookies.
- A skill instruction that could make an agent book, pay, send a message or run a harmful command without the user asking.
- A script that executes untrusted input.

## Scope

The skills are instructions read by an agent, and the scripts under `skills/*/scripts/` run on the user's machine with the standard library only. Only the latest version on `main` is supported.
