# HistoricalBot

A Python bot that posts “on this day” historical events to X (Twitter).

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.7+](https://img.shields.io/badge/python-3.7%2B-blue.svg)](https://www.python.org/)

HistoricalBot turns dated event snapshots into short posts. A collector can pull events from Wikipedia, History.com, and the Calendarific API and write them to text files. The bot then reads those files, picks a handful of events, and publishes them with [Tweepy](https://www.tweepy.org/).

There is no hosted demo. The bot runs on your machine and posts to the X account whose API credentials you supply.

## Contents

- [Features](#features)
- [Tech stack](#tech-stack)
- [Getting started](#getting-started)
- [Scripts](#scripts)
- [Project structure](#project-structure)
- [How it runs](#how-it-runs)
- [Customization](#customization)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [Security](#security)
- [Licence](#licence)
- [Contact](#contact)
- [Disclaimer](#disclaimer)

## Features

- Collects events from Wikipedia (keyword filter), History.com, and Calendarific.
- Deduplicates collected events by year and the start of the description.
- Saves a readable snapshot per date under `historical_events/`.
- Formats tweets with a rotating intro (`On this day`, `Today in`, `#OnThisDay`, and others) and keeps them within 280 characters.
- Posts with the X API v2 client and prints a link to each tweet.
- Keeps API keys in environment variables (via a local `.env` file), not in source.

## Tech stack

- Python 3.7+ (developed with 3.11)
- [Tweepy](https://www.tweepy.org/) for X API v1.1 credential checks and v2 posting
- `requests` and Beautiful Soup for History.com and Calendarific
- The `wikipedia` library for “this day” pages
- `python-dotenv` and `pytz` for configuration and time zones

Declared pins live in [`requirements.txt`](requirements.txt). The collector imports `wikipedia` (`import wikipedia`). That module comes from the [`wikipedia`](https://pypi.org/project/wikipedia/) package. `requirements.txt` currently lists `wikipedia-api`, which is a different library, so install `wikipedia` as well if the import fails.

## Getting started

### Prerequisites

- Python 3.7 or newer
- A network connection while collecting events
- An X developer app with user-context credentials (OAuth 1.0a): API key, API secret, access token, and access token secret
- A [Calendarific](https://calendarific.com/) API key if you want that source (Wikipedia collection does not need it)

### Install

```bash
git clone https://github.com/Hum2a/HistoricalBot.git
cd HistoricalBot
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
pip install wikipedia
```

### Environment variables

Create a `.env` file in the project root. Use your own credentials. Do not commit the file (it is listed in `.gitignore`).

```bash
# Required to post
TWITTER_API_KEY=
TWITTER_API_SECRET=
TWITTER_ACCESS_TOKEN=
TWITTER_ACCESS_TOKEN_SECRET=

# Loaded by config.py; the poster does not read these today
TWITTER_BEARER_TOKEN=
TWITTER_CLIENT_ID=
TWITTER_CLIENT_SECRET=

# Required only for Calendarific collection
CALENDARIFIC_API_KEY=

# Optional
POSTING_INTERVAL=24
TIME_ZONE=UTC
```

| Variable | Used by | Notes |
| --- | --- | --- |
| `TWITTER_API_KEY`, `TWITTER_API_SECRET`, `TWITTER_ACCESS_TOKEN`, `TWITTER_ACCESS_TOKEN_SECRET` | `bot.py` | Required. Missing values stop startup. |
| `TWITTER_BEARER_TOKEN`, `TWITTER_CLIENT_ID`, `TWITTER_CLIENT_SECRET` | `config.py` | Loaded and unused by the current poster. |
| `CALENDARIFIC_API_KEY` | `data_sources.py` | Sent to the Calendarific holidays API. |
| `POSTING_INTERVAL` | `config.py` | Defaults to `24`. Not read by the posting loop. |
| `TIME_ZONE` | `bot.py` | IANA name passed to `pytz`, default `UTC`. |

### Run

Collect events first (the poster only reads files; it does not fetch them):

```bash
python test_sources.py
```

That writes Wikipedia events for 100 days, starting today, into `historical_events/events_YYYYMMDD.txt`.

Then start the poster:

```bash
python bot.py
```

The process stays running. It reads today’s file, posts up to eight tweets with a 5–15 minute pause between them, then sleeps until midnight in `TIME_ZONE` and repeats.

## Scripts

| Command | What it does |
| --- | --- |
| `python test_sources.py` | Fetches Wikipedia events for 100 days and saves text files. Does not call History.com, Calendarific, or X. |
| `python bot.py` | Authenticates with X and posts from today’s saved file. |

`EventsDatabase` in `events_database.py` can merge Wikipedia, History.com, and Calendarific for one month/day and drop near-duplicates. Nothing in `bot.py` or `test_sources.py` calls it yet. Import it from a short script if you want the combined collector:

```python
from events_database import EventsDatabase

events = EventsDatabase().get_todays_events(month=3, day=21)
```

## Project structure

```text
HistoricalBot/
├── bot.py                 # X auth, tweet formatting, posting loop
├── config.py              # Environment variables
├── data_sources.py        # Wikipedia, History.com, Calendarific collectors
├── events_database.py     # Merge, dedupe, and a sample static event
├── test_sources.py        # Batch Wikipedia collector
├── requirements.txt
├── historical_events/     # Saved snapshots (gitignored for new files)
├── CONTRIBUTING.md
├── SECURITY.md
└── LICENSE
```

`historical_events/` is in `.gitignore`. Snapshots already committed stay in the tree; new collection runs stay local unless you add them on purpose.

## How it runs

1. `test_sources.py` asks Wikipedia for the page titled like the date (`March_21`), keeps lines in the Events section that match a keyword list (war, discovered, founded, and similar), and writes `Year` / `Description` / `Source` blocks.
2. `bot.py` parses today’s file. If it is missing or empty, it prints that no events were found and still waits until the next day.
3. It samples at most eight events, builds tweet text, and prints a schedule of random times between now and the end of the day.
4. The loop posts those tweets immediately, one after another, with `time.sleep` of 300–900 seconds. It does not wait for the printed clock times.
5. After the batch it sleeps until 00:00 in `TIME_ZONE`, then builds the next day’s schedule.

History.com collection requests `https://www.history.com/this-day-in-history` and reads card markup. It does not pass the requested month and day in the URL. Calendarific asks for US holidays of type `national`, `observance`, and `historical` for the current year.

## Customization

Timezone and the unused interval come from the environment, not from editing `config.py`:

```bash
TIME_ZONE=Europe/London
POSTING_INTERVAL=24
```

Keyword filtering for Wikipedia lives in `get_wikipedia_events` in `data_sources.py`:

```python
interesting_keywords = [
    "war", "battle", "revolution", "discovered", "invented",
    # Add more keywords here
]
```

Tweet intros and the eight-tweet cap are in `bot.py` (`format_tweet` and `create_daily_schedule`). The gap between posts is the `time.sleep(random.randint(300, 900))` call in `run`.

## Troubleshooting

- **No events for today.** Run `test_sources.py` so `historical_events/events_YYYYMMDD.txt` exists for today’s date in `TIME_ZONE`. An empty Events parse (Wikipedia layout changes, or no keyword hits) also leaves the poster with nothing to say.
- **`No module named wikipedia`.** `pip install wikipedia`. See [Tech stack](#tech-stack).
- **Twitter authentication error.** Set the four OAuth 1.0a variables in `.env`. The app needs permission to post, and the access token must belong to the account that should tweet.
- **Calendarific errors.** Set `CALENDARIFIC_API_KEY`. The key is optional if you only use `test_sources.py`, which calls Wikipedia only.
- **Posts arrive in a burst of 5–15 minutes.** That matches the sleep in `run`. The printed schedule is informational.
- **Rate limits.** Lower the sample size in `create_daily_schedule` or increase the sleep between `create_tweet` calls.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before you open one. This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).

## Security

Report a vulnerability privately as described in [SECURITY.md](SECURITY.md). Never open an issue that contains API keys.

## Licence

Released under the [MIT Licence](LICENSE). Copyright (c) 2026 Humza Butt.

## Contact

Humza Butt — GitHub [@Hum2a](https://github.com/Hum2a). Questions about using the project can also go to a [GitHub issue](https://github.com/Hum2a/HistoricalBot/issues). See [SUPPORT.md](SUPPORT.md).

## Disclaimer

Event text comes from third-party sites and APIs. Your use of Wikipedia, History.com, Calendarific, and the X API has to follow their terms. This repository does not grant rights to that content.
