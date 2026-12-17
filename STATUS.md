# lich-am-viet-nam

## Spec (MVP)
- **Problem:** Provide accurate Vietnamese Lunar Calendar `.ics` feeds (GMT+7 / UTC+7) and an interactive Web Studio so users can subscribe in Google Calendar, Apple Calendar, or Outlook without installing third-party apps.
- **Target / Deploy:** GitHub Actions (daily `.ics` feed generation in `output/`) + GitHub Pages (`docs/` Web Studio).
- **MVP Scope:**
  - [x] Astronomical Vietnamese lunar calculation (UTC+7) for 1900–2099 with rolling 2-year public feeds (full & minimal, VI & EN).
  - [x] Interactive Web Studio (`docs/index.html`) for lunar lookup, custom lunar events, and `.ics` / CLI config export.
  - [x] Automated verification (`verify.ps1`) and CI workflows (`main.yml`, `tests.yml`, `secrets.yml`).
- **Out of Scope (v1):** Statutory compensatory/substitute public holiday schedules; native mobile apps.

## Current Status
- **State:** `READY_TO_SHIP`
- **Next Step:** Maintained automatically via GitHub Actions; monitor scheduled runs and user issues.

## Known Issues / To Fix
- None.
