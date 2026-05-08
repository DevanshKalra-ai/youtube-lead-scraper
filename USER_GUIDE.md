# YouTube Niche Lead Scraper — User Guide

Find YouTube creators in any niche and pull their contact info (emails, Instagram, Twitter/X, TikTok, websites, phone numbers) — all from their video descriptions, automatically.

---

## What It Does

You type a niche → the tool searches YouTube → it grabs every video's description → it extracts contact info from those descriptions → you get a clean table you can export to CSV.

**Example use cases:**
- Lead generation for agencies (find creators to pitch services to)
- Influencer outreach (collect emails for sponsorships)
- Market research (see what's trending in a niche)
- Building an email list for B2B outreach

---

## Requirements

- **Windows PC** with Python 3.10+ installed ([download here](https://www.python.org/downloads/) — tick "Add to PATH" during install)
- Internet connection
- About 30 seconds of setup time

---

## One-Time Setup

Open **PowerShell** or **Command Prompt** and run:

```
py -m pip install yt-dlp flask
```

That's it. No accounts, no API keys, nothing to pay for.

---

## How to Run It

1. Go to the project folder: `C:\Users\HP\Desktop\claude resources\youtube-lead-scraper\`
2. **Double-click `run.bat`**
3. Your browser opens automatically to `http://127.0.0.1:5000`

To stop it, close the black PowerShell window.

---

## How to Use the Web App

### Step 1 — Enter a niche
Type any keyword or phrase that describes the creators you want. Be specific for better results.

**Good niches:**
- `vegan fitness coach`
- `ai automation agency`
- `dropshipping mentor`
- `real estate wholesaling`
- `dog trainer california`

**Too broad (will give noisy results):**
- `fitness`
- `business`
- `marketing`

### Step 2 — Set the count
How many videos to scrape (1–100). Start with **20** to test.

| Count | Time taken |
|-------|------------|
| 10    | ~20 seconds |
| 20    | ~45 seconds |
| 50    | ~2 minutes |
| 100   | ~4–5 minutes |

### Step 3 — "Only with contacts" toggle
- **ON** (default): hides videos whose description has no extractable contact info. Cleaner list.
- **OFF**: shows everything, including videos with no contacts.

### Step 4 — Click **Scrape**
Wait for it to finish. The status bar at the top tells you what's happening.

### Step 5 — Review results
You'll see a table with:
- **Video / Channel** — clickable links to the video and channel
- **Emails** — every email found in the description
- **Socials** — Instagram, Twitter/X, TikTok handles
- **Phones / Sites** — phone numbers and external websites
- **Views** — video view count

### Step 6 — Export CSV
Click **Export CSV** to download all results as a spreadsheet. Open in Excel or Google Sheets.

The CSV includes the full description text too, so you can do more analysis later.

---

## What Gets Extracted

The scraper uses pattern matching to pull these from each description:

| Field | Examples it catches |
|-------|---------------------|
| **Emails** | `contact@brand.com`, `hello@coach.io` |
| **Instagram** | `instagram.com/username`, `IG: @username` |
| **Twitter/X** | `twitter.com/username`, `x.com/username` |
| **TikTok** | `tiktok.com/@username` |
| **Websites** | Any external URL (filters out YouTube/social links) |
| **Phones** | International + local formats with 8+ digits |

Not every video will have all of these — most creators put **at least** an email or website in their description for business inquiries.

---

## Tips for Best Results

1. **Use long-tail niches.** `keto meal prep coach` beats `keto`.
2. **Try variations.** Search the same niche 2–3 ways: `ai agency`, `ai automation business`, `building an ai agency`.
3. **Run smaller batches.** Three runs of 30 = better data than one run of 100, since you can use different keywords.
4. **Sort the CSV by views** in Excel to find the most popular creators first.
5. **Check the channel page manually** — sometimes the email is in the channel "About" tab, not the video description. (This tool only reads video descriptions.)

---

## Troubleshooting

**"py is not recognized"**
→ Python isn't installed or not in PATH. Reinstall from python.org and tick "Add to PATH".

**Browser doesn't open**
→ Manually go to `http://127.0.0.1:5000` after running `run.bat`.

**No results / "Failed"**
→ Wait 60 seconds and retry. YouTube occasionally rate-limits. If it persists, run this to update yt-dlp:
```
py -m pip install -U yt-dlp
```

**Results have no emails for some videos**
→ Normal. Many creators only put an email in their channel "About" page, not in descriptions. The scraper only reads descriptions.

**Tool feels slow**
→ Each video requires a separate fetch. 100 videos = 100 page loads. This is the trade-off for using the free method (no API quotas).

---

## Privacy & Legal

- This tool **only reads publicly visible YouTube descriptions** — the same info anyone can see by clicking "Show more" on a video.
- It does **not** scrape private data, login-walled content, or anything from a logged-in user.
- When using extracted emails for outreach, follow your local laws (GDPR in EU, CAN-SPAM in US, etc.). Always include an unsubscribe option in cold emails.

---

## Cost

**Free.** Forever. No subscriptions, no API keys, no usage caps. The tool runs entirely on your computer using `yt-dlp` (open-source).

---

## CLI Mode (Optional)

For power users — skip the web UI:

```
cd "C:\Users\HP\Desktop\claude resources\youtube-lead-scraper"
py scraper.py "ai automation agency" 30
```

Outputs JSON to the terminal.

---

## File Structure

```
youtube-lead-scraper/
├── run.bat              ← double-click to start
├── app.py               ← Flask web server
├── scraper.py           ← YouTube + contact extraction logic
├── templates/
│   └── index.html       ← web UI
├── README.md            ← technical readme
└── USER_GUIDE.md        ← this file
```

---

## Need Help?

If something breaks or a feature is missing, just describe what you wanted and what happened — most issues are quick fixes.
