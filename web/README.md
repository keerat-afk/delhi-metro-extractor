# Metro Reunite

A public, privacy-safe Delhi Metro Lost & Found explorer. Vite and vanilla JavaScript provide a small client bundle; a Vercel Node.js function checks the latest public API page.

## Develop

Use Node 24 (or supported Node 22.12+) and run `npm ci`, `npm run dev`, `npm test`, and `npm run build` in `web/`. Vercel's root directory is `web`; Vite outputs `dist/`. The local Vite server exposes the same `/api/live` handler used in production.

## Data and privacy

The verified base archive contains 26,850 records collected on 8 December 2026, covering all 2,685 pages with unique source IDs. It contains 240 distinct station labels, including historical spellings, and 91 Palam records. The public JSON includes only allowlisted object classifications, source record references, station, date, time and numeric quantity. Original item names, descriptions, owner names and identifiers are never published. Static and live records use the same sanitizer. Distinct source IDs preserve genuine repeated item descriptions; refreshes merge by source ID.

Potential-value ordering is a manual category review sequence. There are no verified prices, models, conditions or precious materials. “Unusual” identifies curated object categories and does not establish uniqueness. Quantities may refer to a bag or container. Receiving dates are kept as published, including any future dates.

## Freshness

- The complete archive always has its own collection date.
- `/api/live` makes one request for the latest public listing page, caches its sanitized result for five minutes, and reports a source count when accessible. It does not claim to refresh the complete archive.
- HTTP 401/403, non-JSON challenges, timeouts and rate limits produce an explicit archive fallback. No proxies, browser impersonation, challenge solving or access-control bypasses are used.
- The GitHub Actions workflow checks the first ten public pages hourly, using normal browser access and at most one request per second. It only publishes sanitized records and triggers the linked Vercel deployment.
- A complete source refresh is attempted nightly at 02:17 IST (20:47 UTC). It validates every page, row count, unique source IDs and first-page consistency before replacing the archive. If data changes during a full run, or access is restricted, it preserves the previous complete archive. Failed runs are visible in GitHub Actions.
- Scheduled GitHub Actions runs can be delayed or disabled by GitHub's public-repository inactivity policy. No refresh time is presented as guaranteed.

To run the sync manually, install `playwright==1.60.0`, run `python -m playwright install chromium`, then run `python scripts/sync_source.py` from `web/`. Add `--full` to refresh the whole archive. Raw descriptions remain in process memory and are sent to a local sanitizer through stdin; they are not written to public files, logs or GitHub artifacts.

## Verification

Node tests exercise sanitization, accessory exclusions, unverified materials, merge identity, real feed schema, source restrictions and archive integrity. Browser checks cover search, Palam, category and station filtering, sort order, table/card views, item details, pagination, CSV download, empty states and mobile navigation. Public CSV exports contain safe categories rather than raw item descriptions and use an Excel-compatible UTF-8 BOM.

This is an independent research/community tool, not an official DMRC service. Claims and ownership verification must use the official Delhi Metro Lost & Found process.
