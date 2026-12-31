# Contributing

Add or correct a credential in `scripts/records.py`, then run:

```bash
python3 scripts/build.py
```

That rewrites `data/certifications.json`, `site/catalog.js`, and `catalog/`.

A new row needs a public URL and a note of what is free: the lessons, the badge, the exam, or only the exam outline. If the certificate is paid, say so in `cost_model`. Do not list an audit-only Coursera course as free.

If you cannot re-open the provider page, set `status="confirm"`.

Skip marketing, soft-skills, and medical certificates. This catalog is computer science, artificial intelligence, and mathematics.
