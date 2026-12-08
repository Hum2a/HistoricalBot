# Security policy

## Supported versions

HistoricalBot is a single-branch personal project. Security fixes land on `master`. There are no versioned releases.

| Branch | Supported |
| --- | --- |
| `master` | Yes |

## Reporting a vulnerability

Please do not file a public issue for a security problem, and do not include API keys, tokens, or `.env` contents in any report.

Contact Humza Butt via GitHub [@Hum2a](https://github.com/Hum2a) (use a private security advisory on [Hum2a/HistoricalBot](https://github.com/Hum2a/HistoricalBot/security/advisories/new) if GitHub lets you open one).

Include:

- What is affected (`bot.py`, a collector, a dependency, and so on)
- How to reproduce it without embedding live secrets
- The impact you believe it has

You should get an acknowledgement within 7 days. If the report is accepted, a fix will be prepared on `master` and you will be told when it is public. If it is declined (for example, it needs your own API keys to be kept private, which is already the intended setup), the reply will say why.

## Secrets in this repo

Twitter and Calendarific credentials belong only in a local `.env` file. `config.py` reads them with `python-dotenv`. Never commit that file or paste values into issues, pull requests, or logs you share.
