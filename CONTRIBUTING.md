# Contributing

Thanks for wanting to improve trip-planner. Issues and pull requests are welcome; every change is reviewed and merged by the maintainer.

## What helps most

- **A skill that gave a wrong or outdated answer.** Sites change their pages, airlines change their rules. Open an issue with what you asked, what the skill did, and what was true.
- **A new provider, country rule or neighbourhood** in a `references/` file, with the official source.
- **Trigger phrases or a README in another language.**
- **A new skill** for a part of trip planning that is not covered. Open an issue first so we agree on the scope.

## How to propose a change

1. Open an issue for anything larger than a fix, so nobody writes code that will not be merged.
2. Fork the repository and create a branch from `main`.
3. Make the change. Keep one topic per pull request.
4. Check the plugin: `claude plugin validate .` must pass.
5. Open the pull request and fill in the template.

## Rules for skills

- **English** for skill text, code, comments and commit messages. Skills tell the agent to reply in the user's language.
- A skill is one folder under `skills/` with a `SKILL.md`. The frontmatter `description` says when to use it and stays under 1,024 characters.
- **Never book, pay, or contact** a host, airline or authority on the user's behalf. Skills read and compare; the user acts.
- **No personal data** in examples: no real names, bookings, addresses or travel dates. Use neutral examples.
- **No secrets**: no API keys, tokens or cookies, in code or in examples.
- Facts that change (prices, entry rules, airline policies) are looked up at run time on the official source, not hardcoded. If a figure is in a skill, say it is an orientation to verify.
- Scripts use the standard library only and run without an API key.

## Review

The maintainer reviews every pull request and may ask for changes or decline a change that does not fit the project. By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).
