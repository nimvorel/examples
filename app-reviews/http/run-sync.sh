#!/usr/bin/env sh
# Latest reviews of an iOS app as JSON in one HTTP call (waits up to 5 minutes).
curl -s -X POST \
  "https://api.apify.com/v2/acts/nimvorel~app-store-reviews/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"apps": ["https://apps.apple.com/us/app/spotify-music-and-podcasts/id324684580"], "countries": ["us"], "maxReviewsPerApp": 50}'
