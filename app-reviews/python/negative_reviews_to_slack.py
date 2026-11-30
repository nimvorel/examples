"""Negative App Store review alerts: new 1-2 star reviews of your app, optionally to Slack.

Schedule it daily. monitorMode "new" + a stable monitorKey returns only reviews not seen before.

    pip install apify-client
    export APIFY_TOKEN=...                 # required
    export SLACK_WEBHOOK_URL=...           # optional
    python negative_reviews_to_slack.py
"""
import json
import os
import urllib.request

from apify_client import ApifyClient

run_input = {
    "apps": ["https://apps.apple.com/us/app/duolingo-language-lessons/id570060128"],  # URLs or numeric ids
    "countries": ["us", "gb"],
    "maxRating": 2,                         # 1-2 stars only
    "monitorMode": "new",
    "monitorKey": "my-app-negative",
    "includeAppSummary": False,
}

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("nimvorel/app-store-reviews").call(run_input=run_input)
reviews = [r for r in client.dataset(run["defaultDatasetId"]).iterate_items() if r.get("type") == "review"]

lines = [f"{'★' * r['rating']} [{r['country']}] v{r.get('appVersion') or '?'}: {r.get('title') or ''}: {(r.get('text') or '')[:160]}"
         for r in reviews]
summary = f"{len(reviews)} new negative review(s)" + ("\n" + "\n".join(lines[:30]) if lines else "")
print(summary)

webhook = os.environ.get("SLACK_WEBHOOK_URL")
if webhook and reviews:
    req = urllib.request.Request(webhook, data=json.dumps({"text": summary}).encode(),
                                 headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=30)
