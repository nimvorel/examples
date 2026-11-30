#!/usr/bin/env sh
# One HTTP call: run the Actor and get the jobs back as JSON (waits up to 5 minutes).
# Works the same from n8n/Make/Zapier "HTTP request" steps.
curl -s -X POST \
  "https://api.apify.com/v2/acts/nimvorel~career-site-jobs/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"companies": ["stripe.com", "jobs.lever.co/palantir"], "titleKeywords": ["data"], "descriptionFormat": "none"}'
