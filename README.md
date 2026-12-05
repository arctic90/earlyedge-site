# earlyedge-site

Front end of **earlyedge**, a crypto market terminal: a public start page with market state, a sentiment "heat" gauge against BTC, Fear & Greed, funding, liquidations, ETF flows and 24h movers, plus a shared navigation partial and a scoreboard layout for simulated bots.

> This repository contains **UI only**, wired to **synthetic sample data** (`public/data.json`). The production data pipeline, back end and everything that decides what the bots do live elsewhere and are intentionally not part of this repo.

Live site: https://earlyedge.cc

## What is inside

| Path | What |
|---|---|
| `public/` | The static start page (`index.html`, `style.css`, `app.js`, `contact.js`) and `data.json`, the JSON contract the page renders (market state, sentiment series, movers, scoreboard). |
| `partials/nav.html` | Jinja2 tab bar shared by the logged-in pages (active tab, collapsible "More" menu). |
| `demo/strategies.html` | Stand-alone scoreboard layout; seeded in-browser sample data only. |
| `tools/gen_movers.py` | Builds the "biggest 24h moves" list from a public exchange ticker endpoint (no API key). |
| `docs/ARCHITECTURE.md` | How the pieces fit together. |

## Stack

Plain HTML/CSS/vanilla JS (no build step, no cookies, no framework), Jinja2 for the shared partial, Python 3 standard library for the data helper. The page renders from one `data.json` file, so it can be served by any static host.

## Run it

```bash
cd public && python3 -m http.server 8000   # open http://localhost:8000
python3 tools/gen_movers.py                # writes ./movers_latest.json
```

## How it is built and run with Grok Bot / AI agents

The project is built and operated through a multi-agent setup on [Grok Bot](https://grok.com): the owner describes a change in chat, an executor agent works on a dedicated box (editing the code, running tests, previewing on a copy of the site first), and other specialised bots review or monitor the result. Examples of what the agents do here: drafting the start-page layout and copy, generating the SEO structured data, writing the cron-driven data jobs, checking numbers on the page against the source data, and keeping a changelog so every agent knows when something was changed. The agents prepared this repository too: they extracted the UI, replaced live numbers with sample data and ran secret scans before it was published.

## License

MIT, see `LICENSE`. Not investment advice.
