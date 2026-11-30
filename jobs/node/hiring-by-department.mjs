// Hiring-signal summary: open roles per company and department.
//   npm install apify-client
//   APIFY_TOKEN=... node hiring-by-department.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    companies: ['Notion', 'linear.app', 'https://jobs.ashbyhq.com/ramp', 'greenhouse:airbnb'],
    descriptionFormat: 'none',
};

const run = await client.actor('nimvorel/career-site-jobs').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

const counts = {};
for (const job of items) {
    const key = `${job.companyName || job.boardSlug} | ${job.department || 'Other'}`;
    counts[key] = (counts[key] || 0) + 1;
}
console.table(
    Object.entries(counts)
        .sort((a, b) => b[1] - a[1])
        .map(([key, openRoles]) => ({ company_department: key, openRoles })),
);
