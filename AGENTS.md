# AGENTS.md

## Project context

This repository is a CodeCrafters challenge for building a lightweight Claude Code-like CLI in Python.

- The main entry point is [app/main.py](app/main.py).
- Local execution is defined in [your_program.sh](your_program.sh).
- The challenge overview and submission instructions are in [README.md](README.md).

## Debugging workflow

When debugging this project, prefer the smallest reproduction and validate against the actual challenge runner:

1. Reproduce locally with the project entrypoint: ./your_program.sh -p "..."
2. If the issue is environment-related, verify OPENROUTER_API_KEY is set before using the OpenAI client.
3. If the issue is runtime logic, inspect app/main.py first before changing anything else.
4. Validate behavior with the project’s expected CLI contract: the program should read a prompt from the -p argument and print the model response to stdout.

## Repo-specific conventions

- Keep the solution as a single Python CLI entry point unless the challenge explicitly requires more structure.
- Use the existing OpenAI-compatible client configuration in app/main.py rather than introducing a different SDK or abstraction.
- Treat stderr as the place for logs; stdout should carry the final answer from the model.
- The project targets Python 3.14 in [pyproject.toml](pyproject.toml), and local runs should use uv through [your_program.sh](your_program.sh).

## Common pitfalls

- Missing OPENROUTER_API_KEY raises a runtime error before any request is made.
- The CLI requires the -p argument; failing to provide it will exit before the request is sent.
- If the API response has no choices, fail loudly rather than silently continuing.
- For the early stage, the model response must be printed to stdout; debug logs should stay on stderr only.

## Validation

Before considering a fix complete:

- run the local entrypoint with a real prompt;
- confirm there are no unexpected stderr-only errors;
- if relevant, run the challenge submission check with codecrafters submit.
