# Nimvorel examples: hiring signals & App Store review alerts

Copy-paste examples for two data APIs that run on [Apify](https://apify.com/nimvorel):

| API | What you get | Typical use |
|---|---|---|
| [**Greenhouse, Lever & Ashby Jobs Scraper**](https://apify.com/nimvorel/career-site-jobs) | Every open job of the companies you list, read live from their career sites (Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee) in one schema, with salary ranges when published | Hiring signals for sales/RevOps, competitor hiring tracking, niche job boards, alternative data |
| [**App Store Reviews Scraper & Monitor (iOS)**](https://apify.com/nimvorel/app-store-reviews) | Reviews and ratings of any iOS app from the official Apple RSS feeds, per country, with star and keyword filters | Negative-review alerts, competitor review monitoring, crash/refund complaint tracking |

Both have a **monitor mode** (`"monitorMode": "new"`): run them on a schedule and each run returns **only what is new since the last run**. You pay only for new items.

## Quick start

1. Create a free Apify account. The free plan includes monthly platform credit.
2. Copy your API token from *Console → Settings → API & Integrations* and export it. Never commit it.
   ```bash
   export APIFY_TOKEN=...   # PowerShell: $env:APIFY_TOKEN="..."
   ```
3. Run an example:

| Example | Language | What it does |
|---|---|---|
| [`jobs/python/new_jobs_to_slack.py`](jobs/python/new_jobs_to_slack.py) | Python | Daily new jobs at your target accounts, optionally to a Slack webhook |
| [`jobs/node/hiring-by-department.mjs`](jobs/node/hiring-by-department.mjs) | Node.js | Count open roles per company and department (hiring-signal summary) |
| [`jobs/http/run-sync.sh`](jobs/http/run-sync.sh) | curl | One HTTP call, jobs back as JSON. Works from any language or no-code tool |
| [`app-reviews/python/negative_reviews_to_slack.py`](app-reviews/python/negative_reviews_to_slack.py) | Python | New 1–2 star reviews of your app, optionally to Slack |
| [`app-reviews/node/compare-competitors.mjs`](app-reviews/node/compare-competitors.mjs) | Node.js | Average rating and review volume of several apps side by side |
| [`app-reviews/http/run-sync.sh`](app-reviews/http/run-sync.sh) | curl | Latest reviews of an app as JSON in one call |
| [`mcp/README.md`](mcp/README.md) | MCP | Use both tools from Claude, Cursor or any MCP client |

## Tutorials

- [How to track hiring signals from Greenhouse, Lever and Ashby job boards (with code)](https://dev.to/nimvorel/how-to-track-hiring-signals-from-greenhouse-lever-and-ashby-job-boards-with-code-5hl3): the raw public endpoints, the hard parts (discovery, normalization, diffing) and daily alerts.

## Pricing (pay per result)

- Jobs: from $1.00 to $2.00 per 1,000 jobs depending on your Apify plan, plus $0.50 per 1,000 companies checked.
- Reviews: $0.10 per 1,000 reviews plus $0.001 per app and country checked.
- Failed runs are free. See each Actor page for current prices.

## Scheduling without code

Save your input as an Apify **task**, add a **schedule** (e.g. daily at 08:00), and connect the built-in **Slack, email or webhook** integration. The ready-made tasks on each Actor page are a good starting point:

- [Monitor new job postings at your target accounts](https://apify.com/nimvorel/career-site-jobs/examples/monitor-new-jobs-target-accounts)
- [Negative app review alerts](https://apify.com/nimvorel/app-store-reviews/examples/negative-app-review-alerts)

## Data sources

Only official public endpoints: the public job-board APIs of each applicant tracking system and Apple's public customer-review RSS feeds. No logins, no proxies, no browser automation.

## Support

Open an issue in this repository or on the Actor's *Issues* tab. Include the input you used.

---
Maintained by **Nimvorel**. Examples are MIT-licensed.
