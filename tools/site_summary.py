#!/usr/bin/env python3
"""site_summary.py — Generate a structured summary for the built‑in site profile."""

import json
import sys
from datetime import datetime

# Site profile data (static, no external dependency)
SITE_PROFILE = {
    "url": "https://cn-bwsport.com",
    "keywords": ["宝威体育", "体育资讯", "运动社区", "赛事报道"],
    "tags": ["sports", "news", "community", "China"],
    "short_description": "宝威体育 — 专业体育资讯平台，涵盖赛事报道、运动社区与数据分析。",
    "language": "zh-CN",
    "last_updated": "2025-04-01"
}

# Additional metadata for the report
REPORT_META = {
    "generator": "site_summary.py v1.0",
    "timestamp": datetime.utcnow().isoformat() + "Z"
}

def build_structured_summary(profile: dict) -> dict:
    """Convert a profile dict into a structured summary."""
    if not profile:
        raise ValueError("Profile cannot be empty")

    summary = {
        "title": f"Summary for {profile.get('url', 'unknown')}",
        "url": profile["url"],
        "keywords": profile.get("keywords", []),
        "tags": profile.get("tags", []),
        "description": profile.get("short_description", ""),
        "language": profile.get("language", "en"),
        "last_updated": profile.get("last_updated", "N/A"),
        "report_meta": REPORT_META.copy(),
        "keyword_count": len(profile.get("keywords", [])),
        "tag_count": len(profile.get("tags", [])),
    }
    return summary

def format_summary_text(summary: dict) -> str:
    """Return a human‑readable text block from a structured summary."""
    lines = []
    lines.append("=" * 50)
    lines.append(f"  {summary['title']}")
    lines.append("=" * 50)
    lines.append(f"  URL:             {summary['url']}")
    lines.append(f"  Language:        {summary['language']}")
    lines.append(f"  Last updated:    {summary['last_updated']}")
    lines.append(f"  Keywords ({summary['keyword_count']}): {', '.join(summary['keywords'])}")
    lines.append(f"  Tags ({summary['tag_count']}):       {', '.join(summary['tags'])}")
    lines.append(f"  Description:     {summary['description']}")
    lines.append("-" * 50)
    lines.append(f"  Generated:       {summary['report_meta']['timestamp']}")
    lines.append(f"  Generator:       {summary['report_meta']['generator']}")
    lines.append("=" * 50)
    return "\n".join(lines)

def summary_to_json(summary: dict, indent: int = 2) -> str:
    """Return a JSON representation of the summary."""
    return json.dumps(summary, ensure_ascii=False, indent=indent)

def export_summary_files(summary: dict, output_stem: str = "site_summary") -> None:
    """Write summary as both text and JSON files."""
    text_content = format_summary_text(summary)
    json_content = summary_to_json(summary)

    txt_path = f"{output_stem}.txt"
    json_path = f"{output_stem}.json"

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text_content)
    print(f"[INFO] Written text summary to {txt_path}")

    with open(json_path, "w", encoding="utf-8") as f:
        f.write(json_content)
    print(f"[INFO] Written JSON summary to {json_path}")

def main():
    """Entry point: generate summary and optionally export files."""
    try:
        summary = build_structured_summary(SITE_PROFILE)
    except ValueError as e:
        print(f"[ERROR] {e}", file=sys.stderr)
        sys.exit(1)

    # Print to stdout
    print(format_summary_text(summary))
    print()
    print("--- JSON equivalent ---")
    print(summary_to_json(summary))

    # Optionally write files when invoked directly
    if len(sys.argv) > 1 and sys.argv[1] in ("--export", "-e"):
        stem = sys.argv[2] if len(sys.argv) > 2 else "site_summary"
        export_summary_files(summary, output_stem=stem)

if __name__ == "__main__":
    main()