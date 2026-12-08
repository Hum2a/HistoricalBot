# Contributing to HistoricalBot

Thanks for helping improve HistoricalBot. The project is a small Python bot: collectors write “on this day” snapshots, and `bot.py` posts them to X.

## Ways to help

- Report a bug when a collector returns nothing, or when posting fails in a way the README does not already describe.
- Propose a collector fix when Wikipedia, History.com, or Calendarific changes its page or API shape.
- Improve docs, formatting, or tests that do not require live API keys.

## Before you start

1. Open or check an issue so work is not duplicated.
2. Fork [Hum2a/HistoricalBot](https://github.com/Hum2a/HistoricalBot) and branch from `master`.
3. Use Python 3.7+ and a virtual environment. Install from `requirements.txt`, and `pip install wikipedia` if the import fails.

Do not commit `.env`, access tokens, or new dumps of `historical_events/` unless an issue asks for a fixture.

## Development notes

- `python test_sources.py` calls Wikipedia only and writes up to 100 day-files. That is a network call, not a unit test.
- `python bot.py` posts real tweets. Use a throwaway developer app if you need to exercise the poster.
- `POSTING_INTERVAL` and the bearer token, client id, and client secret are loaded in `config.py` and unused by the poster. Call that out if you start using them.
- Match the surrounding style: four-space indents, standard library typing only where the file already uses it.

## Pull requests

- Keep the change focused.
- Describe how you checked it (command run, and whether X or a collector was called).
- Do not include secrets, `.env` files, or screenshots of credentials.
- Code owners are listed in `.github/CODEOWNERS`.

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
