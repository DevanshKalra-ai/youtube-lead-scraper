# Changelog

## 1.1.0 (2026-12-27)

### Fixed
- Domains that contain `x.com`, such as `netflix.com`, `wix.com` and `dropbox.com`, are listed as websites instead of being read as X/Twitter accounts.
- Words such as `https`, `and`, `p` and `reel` are no longer reported as Instagram or X/Twitter handles.
- Digits inside links and email addresses are no longer reported as phone numbers.
- Videos whose only contact is an X/Twitter or TikTok account are kept by the "only with contacts" filter.
- Accents and emoji in the exported CSV display correctly in Excel.
- Invalid input to `/api/scrape` returns a clear 400 error instead of a server error.

### Added
- Phone numbers from WhatsApp links (`wa.me/...`).
- Tests, run on Windows and Linux for every pull request.

### Security
- Exported CSV cells that start with a formula character are escaped, so text from a video description cannot run as a spreadsheet formula.
