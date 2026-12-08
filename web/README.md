# Delhi Metro Lost & Found passenger search

Independent, privacy-safe passenger utility. The existing Vite + vanilla JavaScript stack is retained: a small client bundle, no framework migration, no extractor changes.

## Run

Use Node 24 or Node 22.12+. Run `npm ci`, `npm run dev`, `npm test`, `npm run build`. `npm run preview` serves the static archive; the live endpoint runs in the development server or on Vercel. Deploy this directory as a Vite project with output `dist`. No secrets or environment variables are required.

## Search and accessibility

All 26,850 validated records are locally filtered with a 140 ms search debounce and 25-row pagination. Categories, recorded color words, common synonyms, partial terms and one-edit spelling corrections are searchable. English and Hindi station names come from the official public line APIs, retrieved 8 December 2026. The selector includes 254 station identities and one historical depot listing label, supports interchanges, groups by the first associated line, and remembers the station in localStorage when available. Arrow keys / Enter / Escape operate the station list. `/` focuses item search. Filters are also represented in the URL.

Search does not expose free text. Raw item names, descriptions, personal identifiers, CSV files and checkpoints must remain outside `public` and `dist`. The shared sanitizer releases only fixed object classifications, fixed color words, station, source reference, date/time and numeric quantity. Colors can refer to a component or bag, and gold/silver colors do not verify materials. Date anomalies are retained as published. Distinct source IDs preserve legitimate repeated records.

## Freshness

The full archive collection timestamp and saved latest-page update timestamp are displayed independently. `/api/live` checks one official listing page, with a five-minute cache/cooldown. Restrictions, 429 responses, timeouts and invalid responses preserve the archive and show an honest unavailable status. No challenge bypasses are used. Optional Python sync utilities remain available; the repository's workflow must be explicitly present and linked to the deployment to schedule archive refreshes. This ZIP alone does not configure a scheduled job.

## Official sources and artwork

- Listing: https://delhimetrorail.com/lost-found-list
- Verified helpline 155370: https://delhimetrorail.com/contact-us (checked 8 December 2026)
- Station metadata provenance: `public/data/stations-source.json`
- Original logo: https://delhimetrorail.com/static/media/logo-passenger.d3afd408.svg
- Original mascot: cover image `/Im37` and its original `/SMask` `/Im38`, https://backend.delhimetrorail.com/documents/7402/Compendium-of-System-Improvements-2024.pdf . Extracted and decoded to PNG with the original alpha mask, without redrawing or generating artwork.

DMRC owns its artwork. Included based on the project owner's confirmation of reuse permission in this chat; this project grants no additional rights. The UI clearly states that it is independent and not operated by or affiliated with DMRC.

## Verification

`npm test`: privacy, safe colors, synonyms/typos/Hindi, station matching, station coverage/interchanges, stable-ID merging, source restrictions and complete archive integrity. Browser checks exercise desktop, 390 px and 320 px mobile layouts, English/Hindi station selection and keyboard controls, remembered selection, color search, typo search, category filters, inline recovery, pagination and empty states. No JavaScript errors or horizontal overflow in the tested layouts.
