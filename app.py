"""Flask frontend for YouTube niche lead scraper."""
import csv
import io

from flask import Flask, Response, jsonify, render_template, request

from scraper import search_youtube

app = Flask(__name__)
_cache = {"results": []}


def csv_safe(value):
    """Stop spreadsheets from running scraped text such as "=HYPERLINK(...)" as a formula."""
    if isinstance(value, str) and value.startswith(("=", "+", "-", "@", "\t", "\r")):
        return "'" + value
    return value


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/scrape", methods=["POST"])
def scrape():
    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400
    niche = str(data.get("niche") or "").strip()
    try:
        count = int(data.get("count") or 20)
    except (TypeError, ValueError):
        return jsonify({"error": "count must be a number"}), 400
    only_with_contact = bool(data.get("only_with_contact"))
    if not niche:
        return jsonify({"error": "niche required"}), 400
    count = max(1, min(count, 100))
    results = search_youtube(niche, count)
    if only_with_contact:
        results = [r for r in results if r["has_contact"]]
    _cache["results"] = results
    return jsonify({"count": len(results), "results": results})


@app.route("/api/export.csv")
def export_csv():
    results = _cache["results"]
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["title", "channel", "channel_url", "video_url", "views",
                     "emails", "instagram", "twitter", "tiktok", "phones", "websites", "description"])
    for r in results:
        writer.writerow([csv_safe(v) for v in (
            r.get("title", ""),
            r.get("channel", ""),
            r.get("channel_url", ""),
            r.get("video_url", ""),
            r.get("views", ""),
            "; ".join(r.get("emails", [])),
            "; ".join(r.get("instagram", [])),
            "; ".join(r.get("twitter", [])),
            "; ".join(r.get("tiktok", [])),
            "; ".join(r.get("phones", [])),
            "; ".join(r.get("websites", [])),
            (r.get("description", "") or "").replace("\n", " ").replace("\r", " "),
        )])
    return Response(
        # The BOM makes Excel read the file as UTF-8 instead of garbling accents and emoji.
        "\ufeff" + buf.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=youtube_leads.csv"},
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
