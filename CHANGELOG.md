# Changelog

Notable changes to HistoricalBot, drawn from the git history. Dates are the commit dates on `master`. This project does not publish numbered releases.

## Unreleased

- Added an MIT licence, community health files, and issue and pull request templates.
- Rewrote the README so it matches the collector and the posting loop.

## 2025-03-21

- Load Twitter and bot settings from environment variables via `.env`.
- Ignore `.env`, virtual environments, bytecode, and `historical_events/` in git.
- Verify the logged-in X account and print a link to each posted tweet.
- Expand the README with setup and usage notes.

## 2025-02-27

- Initial working bot: Wikipedia, History.com, and Calendarific collection, event files, and a Tweepy posting loop.
