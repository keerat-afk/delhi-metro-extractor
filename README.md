# Delhi Metro Lost & Found

A Python data extractor and a public dashboard that make Delhi Metro's lost-and-found records easier to search.

**[Open the dashboard](https://delhi-metro-extractor.vercel.app/)** · **[Official DMRC listing](https://delhimetrorail.com/lost-found-list)**

> An independent community project. Verify possible matches and collection requirements directly with DMRC.

## Features

- Search by item category and metro station, with English and Hindi station support.
- Browse a validated archive of 26,850 records across 2,685 pages.
- Use the dashboard on mobile or desktop and export filtered results.
- Keep personal names, raw descriptions and document identifiers out of the public dashboard.
- Resume extraction with checkpoints, retries and page-coverage validation.

## Project files

- **Dashboard source:** [`web/`](web/README.md)
- **Python extractor:** download and unpack [`delhi_metro_extractor.zip`](delhi_metro_extractor.zip)
- **Automatic data refresh:** [GitHub Actions](../../actions/workflows/refresh-data.yml)

## Run locally

```bash
git clone https://github.com/keerat-afk/delhi-metro-extractor.git
cd delhi-metro-extractor/web
npm install
npm run dev
```

To use the Python extractor, unpack the ZIP and follow its included README. The extractor collects item name, description, quantity, station, receiving date and receiving time. Full exports and checkpoints can contain personal information; share only redacted data.

## Data and limitations

The archive is a snapshot, not a guarantee of current availability. Live refresh depends on the source permitting access; the dashboard falls back to its archive when necessary.

Receiving dates are preserved from the source and may contain inconsistencies. They should not be treated as confirmed dates of loss. Check the official listing before making a journey.

The extractor respects rate limits and access restrictions. It does not solve access challenges or bypass authentication.

## Built with

Python · Playwright · JavaScript · Vite · Vercel · GitHub Actions

See [the dashboard README](web/README.md) for deployment, live-data limitations and verification details.
