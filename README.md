# YouTube Niche Lead Scraper

Find creators in any niche on YouTube and automatically extract their contact info — emails, Instagram, Twitter/X, TikTok, websites, and phone numbers — straight from video descriptions.

Built for **lead generation**, **influencer outreach**, and **B2B prospecting**. 100% free, no API keys, no quotas.

[![tests](https://github.com/DevanshKalra-ai/youtube-lead-scraper/actions/workflows/tests.yml/badge.svg)](https://github.com/DevanshKalra-ai/youtube-lead-scraper/actions/workflows/tests.yml) ![Python](https://img.shields.io/badge/python-3.10+-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![No API Key](https://img.shields.io/badge/API_key-not_required-success)

---

## Why this exists

Most YouTube scraping tools either:
- Cost $30–$100/month (Apify, Phantombuster, etc.)
- Require Google API keys with strict daily quotas
- Only export raw descriptions, leaving you to clean contacts manually

This tool does **all three** — searches, scrapes, and extracts contacts — locally, free, with a clean web UI.

---

## Features

- **Niche-based search** — type any keyword, get N matching videos
- **Auto contact extraction** — regex pulls emails, IG/X/TikTok handles, websites, phone numbers from each description
- **Web UI** — clean dark-mode Flask interface, no command line needed
- **CSV export** — one click, opens in Excel/Sheets
- **"Only with contacts" filter** — hides videos with no extractable info
- **CLI mode** — for power users / automation
- **Zero cost, zero quota** — uses [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) under the hood

---

## Demo

![Results table with example data](docs/screenshot.png)

```
Niche: "ai automation agency"   Count: 20   ☑ Only with contacts
─────────────────────────────────────────────────────────────────
Video / Channel             Emails              Socials      Sites
─────────────────────────────────────────────────────────────────
"Build a $10k AI Agency"    contact@brand.com   @brandig     skool.com/...
Michele Torti               —                   —            bit.ly/...
"Start an AAA in 2026"      hello@coach.io      @coachname   coach.io
Jason Wardrop               —                   —            highlevel.com
...
```

---

## Quick Start

### 1. Install Python 3.10+
[python.org/downloads](https://www.python.org/downloads/) — tick **"Add to PATH"** during install.

### 2. Clone & install
```bash
git clone https://github.com/DevanshKalra-ai/youtube-lead-scraper.git
cd youtube-lead-scraper
pip install -r requirements.txt
```

### 3. Run
**Windows:** double-click `run.bat`
**Anywhere:**
```bash
python app.py
```
Then open [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## Usage

### Web UI
1. Enter a niche (e.g. `vegan fitness coach`, `dropshipping mentor`)
2. Set count (1–100)
3. Toggle "only with contacts" if you want a clean list
4. Hit **Scrape** → wait 30s–4min depending on count
5. Click **Export CSV** to download

### CLI
```bash
python scraper.py "ai automation agency" 30
```
Outputs JSON of results to stdout.

---

## What gets extracted

| Field      | Pattern catches                                          |
|------------|----------------------------------------------------------|
| Emails     | Standard RFC-style emails                                |
| Instagram  | `instagram.com/x`, `IG: @x`, `insta: x`                  |
| Twitter/X  | `twitter.com/x`, `x.com/x`, `twitter: @x`                |
| TikTok     | `tiktok.com/@x`                                          |
| Websites   | Any external URL (filters out YouTube/major socials)     |
| Phones     | International and local formats, 8 to 15 digits, and `wa.me` links |

---

## Tech

- [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) — YouTube search + metadata
- [`Flask`](https://flask.palletsprojects.com/) — web server
- Vanilla JS / HTML / CSS — no build step

---

## Tips for better results

- **Long-tail beats broad.** `keto meal prep coach` ≫ `keto`
- **Try variations.** Run the same niche 2–3 ways to widen your net
- **Smaller batches, more keywords** — better than one giant batch
- **Sort the CSV by views** to find top creators first
- Some creators only put emails in their channel "About" tab — this tool only reads video descriptions

---

## Performance

| Videos | Time taken    |
|--------|---------------|
| 10     | ~20s          |
| 20     | ~45s          |
| 50     | ~2 min        |
| 100    | ~4–5 min      |

Each video requires a separate page fetch — the trade-off for needing no API key.

---

## Troubleshooting

**`py is not recognized`** — Reinstall Python with "Add to PATH" enabled.

**No results / "Failed"** — Wait 60s, then update yt-dlp:
```bash
pip install -U yt-dlp
```

**Some videos have no contacts** — Normal. Many creators put contacts in their channel About page, not video descriptions.

---

## Privacy & Legal

- Reads only **publicly visible** YouTube descriptions — same info anyone sees by clicking "Show more."
- Does **not** access private data or anything behind a login.
- When using extracted emails for outreach, follow your local laws (GDPR, CAN-SPAM, etc.) and always include an unsubscribe option.

---

## File structure

```
youtube-lead-scraper/
├── app.py               # Flask backend + CSV export
├── scraper.py           # yt-dlp search + contact extraction
├── templates/
│   └── index.html       # web UI
├── run.bat              # Windows one-click launcher
├── requirements.txt     # pip dependencies
├── USER_GUIDE.md        # detailed end-user guide
└── README.md
```

---

## Roadmap ideas

- [ ] Channel-mode (scrape all videos from one channel)
- [ ] Scrape channel "About" page for emails not in descriptions
- [ ] Deduplicate by channel
- [ ] Bulk niche queue
- [ ] Docker image

PRs welcome.

---

## License

MIT — see [LICENSE](LICENSE).

## Author

Built by [@DevanshKalra-ai](https://github.com/DevanshKalra-ai).
