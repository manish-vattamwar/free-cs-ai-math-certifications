#!/usr/bin/env python3
"""Turn scripts/records.py into JSON, a JS catalog, and Markdown indexes."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from records import records  # noqa: E402

CERT_TYPES = {
    "certificate-of-completion",
    "industry-style-certificate",
    "skill-badge",
    "skills-certificate",
    "proctored-certification",
    "microcredential",
    "statement-of-participation",
    "no-certificate",
}
COST_MODELS = {
    "free",
    "free-learning-paid-exam",
    "free-content-paid-certificate",
    "subscription",
}
EXAM_KINDS = {
    "none",
    "course-quiz",
    "final-exam",
    "project",
    "hands-on-lab",
    "proctored",
    "timed-coding",
}
EXAM_FEES = {"none", "free", "paid"}
DOMAINS = {"computer-science", "artificial-intelligence", "mathematics"}


def slug(value: str) -> str:
    value = value.lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")[:80]


def labels_for(item: dict) -> list[str]:
    labels = set(item.get("extra_labels") or [])
    labels.add("self-paced")
    cost = item["cost_model"]
    kind = item["exam_kind"]
    fee = item["exam_fee"]
    ctype = item["credential_type"]

    if cost == "free":
        labels.add("free-to-earn")
        if ctype != "no-certificate":
            labels.add("free-certificate")
    elif cost == "free-learning-paid-exam":
        labels.add("free-training")
        labels.add("paid-exam")
    elif cost == "free-content-paid-certificate":
        labels.add("free-content")
        labels.add("paid-certificate")
    elif cost == "subscription":
        labels.add("subscription")

    if kind == "none" or fee == "none":
        labels.add("no-exam")
    elif fee == "free":
        labels.add("free-exam")
    elif fee == "paid":
        labels.add("paid-exam")

    if item.get("proctored"):
        labels.add("proctored")
    if kind == "project":
        labels.add("project-based")
    if kind == "hands-on-lab":
        labels.add("hands-on-lab")
    if kind == "timed-coding":
        labels.add("timed-assessment")
    if kind == "final-exam":
        labels.add("final-exam")
    if kind == "course-quiz":
        labels.add("quiz")
    if ctype == "skill-badge":
        labels.add("skill-badge")
    if ctype == "microcredential":
        labels.add("microcredential")
    if ctype == "proctored-certification":
        labels.add("industry-certification")
    if ctype == "statement-of-participation":
        labels.add("statement-of-participation")
    if ctype == "no-certificate":
        labels.discard("free-certificate")
        labels.add("no-certificate")
    if item["status"] == "legacy":
        labels.add("legacy")
    if item["status"] == "confirm":
        labels.add("needs-confirmation")
    if item.get("audience") not in (None, "", "everyone"):
        labels.add("restricted-audience")
    return sorted(labels)


def normalize(raw: list[dict]) -> list[dict]:
    seen = set()
    out = []
    for item in raw:
        if item["credential_type"] not in CERT_TYPES:
            raise SystemExit(f"bad credential type: {item['name']} {item['credential_type']}")
        if item["cost_model"] not in COST_MODELS:
            raise SystemExit(f"bad cost model: {item['name']}")
        if item["exam_kind"] not in EXAM_KINDS:
            raise SystemExit(f"bad exam kind: {item['name']}")
        if item["exam_fee"] not in EXAM_FEES:
            raise SystemExit(f"bad exam fee: {item['name']}")
        unknown = set(item["domains"]) - DOMAINS
        if unknown:
            raise SystemExit(f"bad domains {unknown} on {item['name']}")
        if not item["categories"]:
            raise SystemExit(f"no categories: {item['name']}")
        key = (item["provider"], item["name"])
        if key in seen:
            raise SystemExit(f"duplicate: {key}")
        seen.add(key)
        base = slug(f"{item['provider']}-{item['name']}")
        ident = base
        n = 2
        ids = {row["id"] for row in out}
        while ident in ids:
            ident = f"{base}-{n}"
            n += 1
        out.append(
            {
                "id": ident,
                "name": item["name"],
                "provider": item["provider"],
                "url": item["url"],
                "domains": item["domains"],
                "categories": item["categories"],
                "level": item["level"],
                "credential_type": item["credential_type"],
                "cost_model": item["cost_model"],
                "exam": {
                    "kind": item["exam_kind"],
                    "fee": item["exam_fee"],
                    "fee_note": item.get("fee_note") or "",
                    "proctored": bool(item.get("proctored")),
                    "passing": item.get("passing") or "",
                },
                "duration": item.get("duration") or "",
                "labels": labels_for(item),
                "status": item["status"],
                "audience": item.get("audience") or "everyone",
                "notes": item.get("notes") or "",
                "sources": item.get("sources") or [],
                "verified": item["verified"],
            }
        )
    out.sort(key=lambda row: (row["provider"].lower(), row["name"].lower()))
    return out


def md_escape(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def write_markdown(items: list[dict]) -> None:
    catalog = ROOT / "catalog"
    catalog.mkdir(exist_ok=True)
    by_provider = Counter(row["provider"] for row in items)
    by_cost = Counter(row["cost_model"] for row in items)
    by_domain = Counter()
    for row in items:
        for domain in row["domains"]:
            by_domain[domain] += 1

    lines = [
        "# Catalog index",
        "",
        f"{len(items)} credentials. Regenerate with `python3 scripts/build.py`.",
        "",
        "## Cost model",
        "",
        "| Cost model | Count | Meaning |",
        "| --- | ---: | --- |",
        "| `free` | %d | The award itself costs nothing. |" % by_cost["free"],
        "| `free-learning-paid-exam` | %d | Study material or objectives are free. The exam is paid. |" % by_cost["free-learning-paid-exam"],
        "| `free-content-paid-certificate` | %d | You can watch or read for free. The certificate is paid. |" % by_cost["free-content-paid-certificate"],
        "| `subscription` | %d | A subscription or trial is the usual way in. |" % by_cost["subscription"],
        "",
        "## Domain (a credential can sit in more than one)",
        "",
        "| Domain | Count |",
        "| --- | ---: |",
    ]
    for domain, count in sorted(by_domain.items()):
        lines.append(f"| {domain} | {count} |")
    lines += ["", "## Providers", "", "| Provider | Count |", "| --- | ---: |"]
    for provider, count in by_provider.most_common():
        lines.append(f"| {md_escape(provider)} | {count} |")
    lines.append("")
    (catalog / "INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    grouped: dict[str, list[dict]] = {}
    for row in items:
        grouped.setdefault(row["provider"], []).append(row)
    body = ["# Full catalog", "", "One section per provider. Open `site/index.html` to filter.", ""]
    for provider in sorted(grouped):
        body.append(f"## {provider}")
        body.append("")
        body.append("| Credential | Cost | Exam | Labels |")
        body.append("| --- | --- | --- | --- |")
        for row in grouped[provider]:
            exam = row["exam"]["kind"]
            if row["exam"]["fee"] not in ("none", ""):
                exam += f" ({row['exam']['fee']})"
            if row["exam"]["fee_note"]:
                exam += f"; {row['exam']['fee_note']}"
            link = f"[{md_escape(row['name'])}]({row['url']})"
            label_text = ", ".join(f"`{label}`" for label in row["labels"][:8])
            body.append(f"| {link} | `{row['cost_model']}` | {md_escape(exam)} | {label_text} |")
        body.append("")
    (catalog / "ALL.md").write_text("\n".join(body) + "\n", encoding="utf-8")


def main() -> None:
    items = normalize(records())
    data_dir = ROOT / "data"
    site_dir = ROOT / "site"
    data_dir.mkdir(exist_ok=True)
    site_dir.mkdir(exist_ok=True)
    payload = {
        "verified": "2026-12-31",
        "count": len(items),
        "credentials": items,
    }
    text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    (data_dir / "certifications.json").write_text(text, encoding="utf-8")
    (site_dir / "catalog.js").write_text("window.CATALOG = " + text + ";\n", encoding="utf-8")
    write_markdown(items)
    print(f"wrote {len(items)} credentials")


if __name__ == "__main__":
    main()
