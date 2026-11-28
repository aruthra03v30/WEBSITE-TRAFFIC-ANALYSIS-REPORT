"""Command-line website traffic analysis using only the Python standard library."""
from __future__ import annotations
import argparse
import csv
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

REQUIRED_COLUMNS = {"timestamp", "session_id", "page", "event_type", "source"}

def load_events(csv_path: str | Path) -> list[dict[str, str]]:
    """Load and validate traffic events from a CSV file."""
    with Path(csv_path).open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        if missing:
            raise ValueError(f"CSV is missing required columns: {', '.join(sorted(missing))}")
        events = []
        for line_number, row in enumerate(reader, start=2):
            clean = {key: (value or "").strip() for key, value in row.items() if key}
            if not all(clean.get(key) for key in REQUIRED_COLUMNS):
                continue
            try:
                parsed = datetime.fromisoformat(clean["timestamp"].replace("Z", "+00:00"))
            except ValueError as exc:
                raise ValueError(f"Invalid timestamp on CSV line {line_number}: {clean['timestamp']}") from exc
            clean["_date"] = parsed.date().isoformat()
            events.append(clean)
    if not events:
        raise ValueError("No valid traffic events were found in the CSV file.")
    return events

def analyze_events(events: list[dict[str, str]]) -> dict:
    """Calculate transparent traffic KPIs from normalized event rows."""
    event_counts = Counter(row["event_type"].lower() for row in events)
    pages = Counter(row["page"] for row in events if row["event_type"].lower() in {"pageview", "view"})
    sources = Counter(row["source"] for row in events)
    daily = Counter(row["_date"] for row in events)
    sessions = {row["session_id"] for row in events}
    pageviews = sum(event_counts[name] for name in ("pageview", "view"))
    clicks = event_counts["click"]
    return {
        "total_events": len(events),
        "unique_sessions": len(sessions),
        "pageviews": pageviews,
        "clicks": clicks,
        "click_through_rate_percent": round(clicks / pageviews * 100, 2) if pageviews else 0.0,
        "events_by_type": dict(sorted(event_counts.items())),
        "top_pages": [{"page": name, "pageviews": count} for name, count in pages.most_common(10)],
        "traffic_by_source": dict(sources.most_common()),
        "daily_events": dict(sorted(daily.items())),
    }

def main() -> int:
    parser = argparse.ArgumentParser(description="Summarize website traffic events from a CSV file.")
    parser.add_argument("--input", default="data/sample_website_traffic.csv", help="Input CSV path")
    parser.add_argument("--output", default="outputs/traffic_summary.json", help="Output JSON path")
    args = parser.parse_args()
    try:
        summary = analyze_events(load_events(args.input))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print(f"\\nSaved report to: {output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
