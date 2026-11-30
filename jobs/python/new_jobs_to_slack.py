"""Daily hiring signals: new jobs at your target accounts, optionally posted to Slack.

Run it once a day (cron, GitHub Actions, Apify schedule). With monitorMode "new" and a fixed
monitorKey, each run returns only jobs that appeared since the previous run.

    pip install apify-client
    export APIFY_TOKEN=...                 # required
    export SLACK_WEBHOOK_URL=...           # optional: Slack incoming webhook
    python new_jobs_to_slack.py
"""
import json
import os
import urllib.request

from apify_client import ApifyClient

TARGET_ACCOUNTS = ["stripe.com", "notion.so", "figma.com", "ramp.com", "datadoghq.com"]

run_input = {
    "companies": TARGET_ACCOUNTS,          # names, websites, careers URLs or "greenhouse:slug"
    "titleKeywords": ["engineer", "data", "sales"],
    "monitorMode": "new",                  # only jobs not seen in earlier runs
    "monitorKey": "target-accounts",       # keep it stable between runs
    "descriptionFormat": "none",           # smaller output
}

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("nimvorel/career-site-jobs").call(run_input=run_input)
jobs = list(client.dataset(run["defaultDatasetId"]).iterate_items())

lines = [f"• {j.get('companyName') or j.get('boardSlug')}: {j['title']} ({j.get('location') or 'n/a'}) {j['url']}" for j in jobs]
summary = f"{len(jobs)} new job(s) at your target accounts" + ("\n" + "\n".join(lines[:40]) if lines else "")
print(summary)

webhook = os.environ.get("SLACK_WEBHOOK_URL")
if webhook and jobs:
    req = urllib.request.Request(webhook, data=json.dumps({"text": summary}).encode(),
                                 headers={"Content-Type": "application/json"})
    urllib.request.urlopen(req, timeout=30)
