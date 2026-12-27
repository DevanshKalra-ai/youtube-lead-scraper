"""YouTube niche lead scraper — search by keyword, extract descriptions + contact info."""
import re
from urllib.parse import urlparse

from yt_dlp import YoutubeDL

EMAIL_RE = re.compile(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9-]+(?:\.[a-zA-Z0-9-]+)*\.[a-zA-Z]{2,}")
PHONE_RE = re.compile(r"(?<![\w#@])(?:\(?\+?\d{1,3}\)?[ .-]?)?(?:\(?\d{2,5}\)?[ .-]?)?\d{3,5}[ .-]?\d{4,5}(?!\w)")
WHATSAPP_RE = re.compile(r"(?:wa\.me/|whatsapp\.com/send/?\?phone=)\+?(\d{8,15})(?!\d)", re.IGNORECASE)
URL_RE = re.compile(r"https?://[^\s<>\"')\]]+", re.IGNORECASE)

# Profile links, with or without a scheme. The lookbehind stops "x.com" from
# matching inside other domains such as netflix.com or dropbox.com.
_HOST = r"(?<![\w.@-])(?:https?://)?(?:www\.|m\.|mobile\.)?"
_END = r"(?![\w.]*\w)"
INSTAGRAM_URL_RE = re.compile(_HOST + r"instagram\.com/@?([A-Za-z0-9_.]{1,30})", re.IGNORECASE)
TWITTER_URL_RE = re.compile(_HOST + r"(?:twitter|x)\.com/@?([A-Za-z0-9_]{1,15})(?!\w)", re.IGNORECASE)
TIKTOK_URL_RE = re.compile(_HOST + r"tiktok\.com/@([A-Za-z0-9_.]{2,30})", re.IGNORECASE)

# Written handles: "IG: @name", "insta: name", "Twitter @name". Either a colon
# or an @ is required, so prose like "follow my insta and" is not a handle.
_LABEL = r"(?<!\w)(?:%s)(?:[ \t]*:[ \t]*@?|[ \t]+@)"
INSTAGRAM_TEXT_RE = re.compile(_LABEL % "instagram|insta|ig" + r"([A-Za-z0-9_.]{2,30})" + _END, re.IGNORECASE)
TWITTER_TEXT_RE = re.compile(_LABEL % "twitter" + r"([A-Za-z0-9_]{2,15})" + _END, re.IGNORECASE)

SOCIAL_DOMAINS = ("youtube.com", "youtu.be", "instagram.com", "twitter.com", "x.com", "tiktok.com", "facebook.com")

# First path segments that are pages on the site, not accounts.
NOT_HANDLES = {
    "instagram": {"p", "reel", "reels", "stories", "explore", "tv", "accounts"},
    "twitter": {"i", "home", "intent", "share", "search", "hashtag", "explore"},
}


def _phones(text: str, prose: str) -> list[str]:
    unique = {}
    for phone in PHONE_RE.findall(prose) + ["+" + n for n in WHATSAPP_RE.findall(text)]:
        if ")" not in phone:
            phone = phone.lstrip("(")
        digits = re.sub(r"\D", "", phone)
        if 8 <= len(digits) <= 15:
            unique.setdefault(digits, phone)
    return sorted(unique.values())


def _is_social(url: str) -> bool:
    try:
        host = (urlparse(url).hostname or "").lower()
    except ValueError:
        return False
    return any(host == d or host.endswith("." + d) for d in SOCIAL_DOMAINS)


def _handles(text: str, prose: str, url_re: re.Pattern, text_re: re.Pattern | None, skip: set[str] = frozenset()) -> list[str]:
    found = url_re.findall(text) + (text_re.findall(prose) if text_re else [])
    unique = {}
    for handle in (h.rstrip(".") for h in found):
        if handle and handle.lower() not in skip:
            unique.setdefault(handle.lower(), handle)
    return sorted(unique.values())


def extract_contacts(text: str) -> dict:
    text = text or ""
    urls = [u.rstrip(".,;:!?*") for u in URL_RE.findall(text)]
    # Links and emails contain digits and words that look like phones or handles.
    prose = EMAIL_RE.sub(" ", URL_RE.sub(" ", text))
    return {
        "emails": sorted({m.lower() for m in EMAIL_RE.findall(text)}),
        "instagram": _handles(text, prose, INSTAGRAM_URL_RE, INSTAGRAM_TEXT_RE, NOT_HANDLES["instagram"]),
        "twitter": _handles(text, prose, TWITTER_URL_RE, TWITTER_TEXT_RE, NOT_HANDLES["twitter"]),
        "tiktok": _handles(text, prose, TIKTOK_URL_RE, None),
        "websites": sorted({u for u in urls if not _is_social(u)}),
        "phones": _phones(text, prose),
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
                "has_contact": any(contacts.values()),
            })
    return results


if __name__ == "__main__":
    import json
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    niche = sys.argv[1] if len(sys.argv) > 1 else "fitness coach"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    print(json.dumps(search_youtube(niche, n), indent=2, ensure_ascii=False))
