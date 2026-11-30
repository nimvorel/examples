// Compare competitors: average rating and recent review volume per app.
//   npm install apify-client
//   APIFY_TOKEN=... node compare-competitors.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    apps: ['Duolingo', 'Babbel', 'Busuu'], // app names, App Store URLs or numeric ids
    countries: ['us'],
    maxReviewsPerApp: 100,
    includeAppSummary: true,
};

const run = await client.actor('nimvorel/app-store-reviews').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

const byApp = {};
for (const it of items) {
    const a = (byApp[it.appId] ??= { app: it.appName ?? it.appId, storeRating: null, ratings: 0, recentReviews: 0, recentAvg: 0 });
    if (it.type === 'app') { a.storeRating = it.averageRating; a.ratings = it.ratingCount; a.app = it.name ?? a.app; }
    if (it.type === 'review') { a.recentAvg += it.rating; a.recentReviews += 1; }
}
console.table(Object.values(byApp).map((a) => ({
    ...a,
    recentAvg: a.recentReviews ? +(a.recentAvg / a.recentReviews).toFixed(2) : null,
})));
