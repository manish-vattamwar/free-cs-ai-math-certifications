# Free CS, AI, and math credentials

A catalog of **468** public credentials in computer science, artificial intelligence, and mathematics, classified by what you actually get and who pays.

| | |
| --- | ---: |
| Free to earn (certificate, badge, or free proctored exam) | 392 |
| Free training, paid exam | 64 |
| Free lessons, paid certificate | 11 |
| Providers | 53 |
| Checked | 31 December 2026 |

Open [`site/index.html`](site/index.html) and filter by domain, free exam, paid exam, proctored exam, projects, and badges. The same data is in [`data/certifications.json`](data/certifications.json). Provider counts are in [`catalog/INDEX.md`](catalog/INDEX.md). Every row is also in [`catalog/ALL.md`](catalog/ALL.md).

## What the labels mean

People use "free certification" for three different things. This repo keeps them apart.

| Label | What it means |
| --- | --- |
| `free-certificate` | The award costs nothing. |
| `free-exam` | A quiz, project set, lab, or proctored exam is part of earning it, and that assessment is free. |
| `paid-exam` | The exam costs money. Training or the exam outline is often free. |
| `paid-certificate` | You can study free. The certificate is a paid upgrade or a subscription. |
| `proctored` | Someone checks your identity. Oracle's free foundations exams are in this group. A Coursera quiz is not. |
| `skill-badge` | A badge or learning-path trophy, not a vendor certification. |
| `needs-confirmation` | Named in a 2026 public catalog. Open the provider page before you rely on it. |

A freeCodeCamp certificate and an AWS Certified exam can both go on a résumé. They are not the same kind of evidence. The `credential_type` field says which one you finished.

## Where to start

**Free and proctored.** Oracle's foundations exams, including OCI Foundations, OCI AI Foundations, Agentic AI Foundations, and OCI Architect Associate, were free as of Oracle's August 2026 update, with online proctoring.

**Free and serious, not proctored.** freeCodeCamp (including the Version 10 exams), Harvard CS50's free certificate, HackerRank's timed skills tests, Microsoft Applied Skills labs, and AWS microcredentials.

**Math.** Saylor's free final-exam certificates (discrete structures, statistics, algebra, geometry), WorldQuant University's linear algebra, statistics, and Python essentials, OpenLearn statements of participation, and the MathWorks statistics and optimization onramps.

**Paid exam, free study.** Microsoft fundamentals (AZ-900, AI-901, and the data and security fundamentals exams), AWS Cloud Practitioner and AI Practitioner, Google Cloud's generative AI and associate exams, CompTIA, ISC2, the Python Institute, and Kubernetes (CKA, CKAD, CKS). Prices in the data are US list prices from late 2026 and vary by country.

**Looks free until the certificate step.** DeepLearning.AI, most Coursera and edX verified certificates, and Elements of AI's follow-on course Building AI (€50 for the certificate). Those rows use `free-content-paid-certificate` so they are not counted as free credentials.

## What was scraped

Rows were taken from provider pages and 2026 roundups, then normalized by hand into one schema:

- freeCodeCamp curriculum and certification config
- Harvard CS50 certificate pages
- University of Helsinki (Elements of AI, Full Stack Open, and related MOOCs)
- IBM SkillsBuild digital credentials and Cognitive Class badges
- Kaggle Learn as listed on the live courses page
- HackerRank skills verification
- Google Machine Learning Crash Course and Google Skills badges
- Cisco Networking Academy badges
- Microsoft Learn trophies, Applied Skills, and paid exams
- AWS Educate, free microcredentials, and paid certifications
- Oracle MyLearn free foundations exams
- Saylor University catalog
- MathWorks, Wolfram U, WorldQuant University, OpenLearn
- MongoDB skill badges and associate exams
- Fortinet NSE 1–3, Databricks free badges, Hugging Face, Claude Academy
- CompTIA, ISC2, Python Institute, Google Cloud, NVIDIA, CNCF exam fees where published

CodeSignal, Simplilearn SkillUp, upGrad, FutureLearn, and openHPI rows are marked `needs-confirmation` because a 2026 index named them and the individual course page was not re-opened.

Eighty rows carry that flag. Offerings move. A badge that was free in December 2026 can become a trial later.

## Rebuild

```bash
python3 scripts/build.py
```

Edit `scripts/records.py` only. The JSON, the browser catalog, and the Markdown indexes are generated. Field meanings are in [`SCHEMA.md`](SCHEMA.md).

## Not in this catalog

Khan Academy, MIT OpenCourseWare, fast.ai, and The Odin Project are strong free courses and do not issue a formal certificate, so they are not listed as credentials. LinkedIn Learning is one subscription row rather than hundreds of course titles, because access usually depends on a subscription. Marketing and soft-skill certificates were left out on purpose.

This project is not affiliated with, or endorsed by, any provider named here. Names are used so you can find the real page.
