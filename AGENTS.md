# Repository Guidelines

## Project Structure & Module Organization
- `tree_of_thought.py` holds the core reasoning pipeline and current entry point.
- Add shared utilities under a `tot/` package once modules grow beyond the single script.
- Place reproducible experiments in `experiments/<date>-<slug>/` with README notes and seed values.
- Keep exploratory notebooks in `notebooks/`; clear outputs before committing or use git-lfs for heavy artifacts.

## Build, Test, and Development Commands
- `python -m venv .venv && source .venv/bin/activate` — create and enter an isolated Python environment.
- `pip install -r requirements.txt` — install runtime, lint, and test dependencies together.
- `python tree_of_thought.py --help` — smoke-test CLI wiring after logic changes.
- `pytest` — run the full automated test suite living in `tests/`.
- `ruff check .` and `black .` — lint and format the codebase before pushing.

## Coding Style & Naming Conventions
- Follow PEP 8 with 4-space indentation and an 88-character soft line limit.
- Modules use lowercase_with_underscores (`reasoning_graph.py`), classes use PascalCase, functions snake_case, constants UPPER_SNAKE.
- Document public functions with concise Google-style docstrings; include type hints for new code.
- Store prompt templates under `prompts/` with `.md` suffix and descriptive filenames.

## Testing Guidelines
- Mirror package layout inside `tests/` so every module has a matching test module.
- Name tests `test_<unit>` and use pytest fixtures for model or API mocks.
- Target ≥85% coverage overall and explicitly cover branching heuristics and failure modes.
- Flag slow or live-inference scenarios with `@pytest.mark.slow` and keep them off by default.
- Before submitting a PR, run `pytest --maxfail=1 --disable-warnings -q` for a quick regression scan.

## Commit & Pull Request Guidelines
- History is fresh; adopt Conventional Commits (e.g., `feat: add beam search heuristics`).
- Keep commits focused; include reasoning and expected impact in the body when behavior changes.
- PR descriptions should summarize intent, list manual/automated test evidence, and link tracking issues (`Closes #42`).
- Include logs, screenshots, or sample outputs when altering inference behavior; request reviews from owners of affected modules.

## Security & Configuration Tips
- Never commit secrets; load API keys from `.env` via `python-dotenv` and document required keys in `docs/configuration.md`.
- Validate external prompt or model integrations in staging before production merges to avoid prompt injection regressions.
- Record third-party service dependencies and rate limits in `docs/integrations.md` for quick onboarding.
