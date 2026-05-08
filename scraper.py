"""YouTube niche lead scraper — search by keyword, extract descriptions + contact info."""
import re
from yt_dlp import YoutubeDL

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(r"(?:(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3,4}[\s.-]?\d{4})")
INSTAGRAM_RE = re.compile(r"(?:instagram\.com/|(?<!\w)ig[:\s]+@?|(?<!\w)insta[:\s]+@?)([A-Za-z0-9_.]{2,30})", re.I)
TWITTER_RE = re.compile(r"(?:twitter\.com/|x\.com/|(?<!\w)twitter[:\s]+@?)([A-Za-z0-9_]{2,15})", re.I)
TIKTOK_RE = re.compile(r"tiktok\.com/@?([A-Za-z0-9_.]{2,30})", re.I)
URL_RE = re.compile(r"https?://[^\s)>\]]+", re.I)

SOCIAL_DOMAINS = ("youtube.com", "youtu.be", "instagram.com", "twitter.com", "x.com", "tiktok.com", "facebook.com")


def extract_contacts(text: str) -> dict:
    if not text:
        text = ""
    emails = sorted(set(m.lower() for m in EMAIL_RE.findall(text)))
    instagram = sorted(set(INSTAGRAM_RE.findall(text)))
    twitter = sorted(set(TWITTER_RE.findall(text)))
    tiktok = sorted(set(TIKTOK_RE.findall(text)))
    all_urls = URL_RE.findall(text)
    websites = sorted(set(
        u.rstrip(".,);:") for u in all_urls
        if not any(d in u.lower() for d in SOCIAL_DOMAINS)
    ))
    phones_raw = PHONE_RE.findall(text)
    phones = sorted(set(p.strip() for p in phones_raw if len(re.sub(r"\D", "", p)) >= 8))
    return {
        "emails": emails,
        "instagram": instagram,
        "twitter": twitter,
        "tiktok": tiktok,
        "websites": websites,
        "phones": phones,
    }


def search_youtube(niche: str, count: int = 20) -> list[dict]:
    """Search YouTube by niche keyword and return videos with descriptions + contacts."""
    search_url = f"ytsearch{count}:{niche}"
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": False,
        "ignoreerrors": True,
    }
    results = []
    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(search_url, download=False)
        entries = info.get("entries", []) if info else []
        for e in entries:
            if not e:
                continue
            description = e.get("description") or ""
            contacts = extract_contacts(description)
            results.append({
                "title": e.get("title"),
                "video_url": e.get("webpage_url") or f"https://youtu.be/{e.get('id','')}",
                "channel": e.get("uploader") or e.get("channel"),
                "channel_url": e.get("uploader_url") or e.get("channel_url"),
                "views": e.get("view_count"),
                "duration": e.get("duration"),
                "description": description,
                **contacts,
                "has_contact": bool(contacts["emails"] or contacts["instagram"] or contacts["websites"] or contacts["phones"]),
            })
    return results


if __name__ == "__main__":
    import json, sys
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    niche = sys.argv[1] if len(sys.argv) > 1 else "fitness coach"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    print(json.dumps(search_youtube(niche, n), indent=2, ensure_ascii=False))
