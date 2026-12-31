"""CS, AI, and math credentials compiled from public provider pages.

Checked 2026-12-31 against provider sites and roundups (Class Central,
IBM SkillsBuild, Kaggle Learn, HackerRank, Oracle MyLearn, Microsoft Learn,
AWS, Saylor, freeCodeCamp). Fees are US list prices when a public figure
was found; they vary by country and change. Confirm on the provider page
before you pay or put a credential on a résumé.
"""

VERIFIED = "2026-12-31"


def R(
    name,
    provider,
    url,
    domains,
    categories,
    level="unspecified",
    credential_type="certificate-of-completion",
    cost_model="free",
    exam_kind="none",
    exam_fee="none",
    duration="",
    passing="",
    proctored=False,
    status="active",
    notes="",
    sources=None,
    extra_labels=None,
    fee_note="",
    audience="everyone",
):
    return {
        "name": name,
        "provider": provider,
        "url": url,
        "domains": domains,
        "categories": categories,
        "level": level,
        "credential_type": credential_type,
        "cost_model": cost_model,
        "exam_kind": exam_kind,
        "exam_fee": exam_fee,
        "duration": duration,
        "passing": passing,
        "proctored": proctored,
        "status": status,
        "notes": notes,
        "sources": sources or [],
        "extra_labels": extra_labels or [],
        "fee_note": fee_note,
        "audience": audience,
        "verified": VERIFIED,
    }


def many(template, rows):
    """rows are tuples of overrides merged onto a shared template."""
    out = []
    for row in rows:
        item = dict(template)
        item.update(row)
        out.append(R(**item))
    return out


def records():
    items = []
    items.extend(_freecodecamp())
    items.extend(_harvard())
    items.extend(_helsinki())
    items.extend(_kaggle())
    items.extend(_hackerrank())
    items.extend(_google())
    items.extend(_ibm())
    items.extend(_cisco())
    items.extend(_microsoft())
    items.extend(_aws())
    items.extend(_oracle())
    items.extend(_saylor())
    items.extend(_math_vendors())
    items.extend(_openlearn())
    items.extend(_mongodb())
    items.extend(_security())
    items.extend(_anthropic_hf())
    items.extend(_paid_industry())
    items.extend(_paid_content())
    items.extend(_other_free())
    return items


def _freecodecamp():
    base = "https://www.freecodecamp.org/learn"
    src = [
        "https://www.freecodecamp.org/",
        "https://github.com/freeCodeCamp/freeCodeCamp/blob/d1d3d36e/shared/config/certification-settings.ts",
        "https://www.freecodecamp.org/news/christmas-gifts-freecodecamp-community-2025/",
    ]
    note_exam = (
        "freeCodeCamp states that courses, projects, exams, and certifications are free. "
        "Version 10 certifications add a final exam. Older project certifications remain listed in the curriculum config."
    )
    v10 = [
        ("Responsive Web Design", "web-development", "beginner", "https://www.freecodecamp.org/learn/responsive-web-design-v9/"),
        ("JavaScript", "programming-languages", "beginner", "https://www.freecodecamp.org/learn/javascript-v9/"),
        ("Python", "programming-languages", "beginner", "https://www.freecodecamp.org/learn/python-v9/"),
        ("Relational Databases", "databases", "intermediate", "https://www.freecodecamp.org/learn/relational-databases-v9/"),
    ]
    out = []
    for name, cat, level, url in v10:
        out.append(
            R(
                f"freeCodeCamp {name} Certification",
                "freeCodeCamp",
                url,
                ["computer-science"],
                [cat],
                level,
                "industry-style-certificate",
                "free",
                "final-exam",
                "free",
                notes=note_exam + " Version 10 exam track announced as live by December 2025.",
                sources=src,
                extra_labels=["verified-url"],
            )
        )
    classic = [
        ("Responsive Web Design", ["web-development"], "beginner", "responsive-web-design", "project"),
        ("JavaScript Algorithms and Data Structures", ["algorithms-data-structures", "programming-languages"], "beginner", "javascript-algorithms-and-data-structures-v8", "project"),
        ("Front End Development Libraries", ["web-development"], "intermediate", "front-end-development-libraries", "project"),
        ("Data Visualization", ["data-analytics"], "intermediate", "data-visualization", "project"),
        ("Relational Database", ["databases"], "intermediate", "relational-database", "project"),
        ("Back End Development and APIs", ["web-development", "software-engineering"], "intermediate", "back-end-development-and-apis", "project"),
        ("Quality Assurance", ["software-engineering"], "intermediate", "quality-assurance", "project"),
        ("Scientific Computing with Python", ["programming-languages", "mathematics"], "intermediate", "scientific-computing-with-python", "project"),
        ("Data Analysis with Python", ["data-science"], "intermediate", "data-analysis-with-python", "project"),
        ("Information Security", ["cybersecurity"], "intermediate", "information-security", "project"),
        ("Machine Learning with Python", ["machine-learning"], "intermediate", "machine-learning-with-python", "project"),
        ("College Algebra with Python", ["mathematics", "programming-languages"], "beginner", "college-algebra-with-python", "project"),
        ("Foundational C# with Microsoft", ["programming-languages"], "beginner", "foundational-c-sharp-with-microsoft", "final-exam"),
    ]
    for name, cats, level, slug, kind in classic:
        domains = ["computer-science"]
        if "machine-learning" in cats:
            domains.append("artificial-intelligence")
        if "mathematics" in cats:
            domains.append("mathematics")
        out.append(
            R(
                f"freeCodeCamp {name}",
                "freeCodeCamp",
                f"https://www.freecodecamp.org/learn/{slug}/",
                domains,
                cats,
                level,
                "industry-style-certificate",
                "free",
                kind,
                "free",
                passing="Project certifications require the 5 certification projects. Foundational C# uses a free exam.",
                notes="Listed in freeCodeCamp's currentCertifications config. The organization says the certificate stays claimable at a public URL.",
                sources=src,
            )
        )
    out.append(
        R(
            "freeCodeCamp Legacy Full Stack Development",
            "freeCodeCamp",
            base,
            ["computer-science"],
            ["web-development", "software-engineering"],
            "advanced",
            "industry-style-certificate",
            "free",
            "project",
            "free",
            status="legacy",
            notes="Claimed only after a set of other freeCodeCamp certifications. A newer Full Stack Developer exam certification was still rolling out through 2026.",
            sources=src,
            extra_labels=["legacy"],
        )
    )
    for name, slug in [
        ("Legacy Front End Development", "legacy-front-end"),
        ("Legacy Data Visualization", "legacy-data-visualization"),
        ("Legacy Back End Development", "legacy-back-end"),
        ("Legacy Information Security and Quality Assurance", "information-security-and-quality-assurance"),
        ("JavaScript Algorithms and Data Structures (legacy)", "javascript-algorithms-and-data-structures"),
    ]:
        out.append(
            R(
                f"freeCodeCamp {name}",
                "freeCodeCamp",
                base,
                ["computer-science"],
                ["web-development"] if "Security" not in name else ["cybersecurity"],
                "intermediate",
                "industry-style-certificate",
                "free",
                "project",
                "free",
                status="legacy",
                notes=f"Legacy slug `{slug}`. Projects remain available; this is not the Version 10 exam track.",
                sources=src,
                extra_labels=["legacy"],
            )
        )
    return out


def _harvard():
    src = ["https://www.classcentral.com/report/free-certificates/", "https://cs50.harvard.edu/ai/certificate/"]
    rows = [
        ("CS50x: Introduction to Computer Science", "https://cs50.harvard.edu/x/", ["computer-science-fundamentals", "programming-languages"], ["computer-science"], "beginner", "11 weeks of material"),
        ("CS50P: Introduction to Programming with Python", "https://cs50.harvard.edu/python/", ["programming-languages"], ["computer-science"], "beginner", "10 weeks of material"),
        ("CS50 AI: Introduction to Artificial Intelligence with Python", "https://cs50.harvard.edu/ai/", ["machine-learning", "artificial-intelligence"], ["computer-science", "artificial-intelligence"], "intermediate", "7 weeks of material"),
        ("CS50W: Web Programming with Python and JavaScript", "https://cs50.harvard.edu/web/", ["web-development"], ["computer-science"], "intermediate", "9 weeks of material"),
        ("CS50 Cybersecurity", "https://cs50.harvard.edu/cybersecurity/", ["cybersecurity"], ["computer-science"], "beginner", "5 weeks of material"),
        ("CS50 SQL: Introduction to Databases with SQL", "https://cs50.harvard.edu/sql/", ["databases"], ["computer-science"], "beginner", "7 weeks of material"),
        ("CS50R: Introduction to Programming with R", "https://cs50.harvard.edu/r/", ["data-science", "statistics-probability"], ["computer-science", "mathematics"], "beginner", ""),
        ("CS50 Scratch", "https://cs50.harvard.edu/scratch/", ["programming-languages"], ["computer-science"], "beginner", "9 weeks of material"),
        ("CS50 for Business Professionals", "https://cs50.harvard.edu/business/", ["computer-science-fundamentals"], ["computer-science"], "beginner", ""),
        ("CS50 for Lawyers", "https://cs50.harvard.edu/law/", ["computer-science-fundamentals"], ["computer-science"], "beginner", ""),
    ]
    out = []
    for name, url, cats, domains, level, duration in rows:
        out.append(
            R(
                name,
                "Harvard University (CS50)",
                url,
                domains,
                cats,
                level,
                "certificate-of-completion",
                "free",
                "project",
                "free",
                duration=duration,
                passing="At least 70% on each required project for the free CS50 certificate, where the course states that rule.",
                notes="Free CS50 certificate comes from Harvard OpenCourseWare-style submission. A separate edX verified certificate is paid and optional.",
                sources=src,
                extra_labels=["academic", "optional-paid-upgrade"],
            )
        )
    return out


def _helsinki():
    src = [
        "https://www.elementsofai.com/faq/i-have-passed-an-elements-of-ai-course-where-is-my-certificate-2",
        "https://www.classcentral.com/report/free-developer-it-certifications/",
    ]
    return [
        R("Elements of AI: Introduction to AI", "University of Helsinki and MinnaLearn", "https://www.elementsofai.com/", ["artificial-intelligence"], ["generative-ai", "artificial-intelligence"], "beginner", "certificate-of-completion", "free", "course-quiz", "free", "about 6 weeks suggested", "At least 90% of exercises completed and at least half correct, including peer review.", notes="Digital certificate is free. Open University of Helsinki may record 2 ECTS for eligible learners. Not a proctored industry exam.", sources=src, extra_labels=["academic"]),
        R("Ethics of AI", "University of Helsinki", "https://ethics-of-ai.mooc.fi/", ["artificial-intelligence"], ["artificial-intelligence"], "beginner", "certificate-of-completion", "free", "course-quiz", "free", notes="Free University of Helsinki MOOC certificate. Confirm current completion rules on the course page.", sources=src, extra_labels=["academic"], status="confirm"),
        R("Building AI", "University of Helsinki and MinnaLearn", "https://buildingai.elementsofai.com/", ["artificial-intelligence", "computer-science"], ["machine-learning", "programming-languages"], "intermediate", "certificate-of-completion", "free-content-paid-certificate", "course-quiz", "paid", notes="Course content is free. The shareable certificate costs €50 including VAT where applicable.", sources=src, fee_note="€50 certificate", extra_labels=["academic"]),
        R("Full Stack Open", "University of Helsinki", "https://fullstackopen.com/en/", ["computer-science"], ["web-development"], "intermediate", "certificate-of-completion", "free", "project", "free", notes="Free certificate from submitted exercises. University exam credit is separate. Extra certificates exist for GraphQL, relational databases, TypeScript, CI/CD, containers, and React Native parts.", sources=src, extra_labels=["academic"]),
        R("Full Stack Open: GraphQL", "University of Helsinki", "https://fullstackopen.com/en/", ["computer-science"], ["web-development"], "intermediate", "certificate-of-completion", "free", "project", "free", notes="Part certificate inside Full Stack Open.", sources=src),
        R("Full Stack Open: Relational databases", "University of Helsinki", "https://fullstackopen.com/en/", ["computer-science"], ["databases", "web-development"], "intermediate", "certificate-of-completion", "free", "project", "free", sources=src),
        R("Full Stack Open: TypeScript", "University of Helsinki", "https://fullstackopen.com/en/", ["computer-science"], ["programming-languages", "web-development"], "intermediate", "certificate-of-completion", "free", "project", "free", sources=src),
        R("Full Stack Open: CI/CD", "University of Helsinki", "https://fullstackopen.com/en/", ["computer-science"], ["devops"], "intermediate", "certificate-of-completion", "free", "project", "free", sources=src),
        R("Full Stack Open: Containers", "University of Helsinki", "https://fullstackopen.com/en/", ["computer-science"], ["devops"], "intermediate", "certificate-of-completion", "free", "project", "free", sources=src),
        R("Full Stack Open: React Native", "University of Helsinki", "https://fullstackopen.com/en/", ["computer-science"], ["mobile"], "intermediate", "certificate-of-completion", "free", "project", "free", sources=src),
        R("Java Programming (MOOC.fi)", "University of Helsinki", "https://java-programming.mooc.fi/", ["computer-science"], ["programming-languages"], "beginner", "certificate-of-completion", "free", "project", "free", notes="University of Helsinki Java MOOC. Free completion certificate; university credits are a separate path.", sources=["https://java-programming.mooc.fi/"], extra_labels=["academic"], status="confirm"),
        R("Cyber Security Base", "University of Helsinki", "https://cybersecuritybase.mooc.fi/", ["computer-science"], ["cybersecurity"], "intermediate", "certificate-of-completion", "free", "project", "free", notes="Academic MOOC with a free certificate path. Confirm the current module list.", sources=src, extra_labels=["academic"], status="confirm"),
        R("DevOps with Docker", "University of Helsinki", "https://devopswithdocker.com/", ["computer-science"], ["devops"], "intermediate", "certificate-of-completion", "free", "project", "free", notes="Free University of Helsinki course. Confirm whether a certificate is still issued for the current offering.", sources=["https://devopswithdocker.com/"], status="confirm"),
    ]


def _kaggle():
    src = ["https://www.kaggle.com/learn", "https://www.kaggle.com/learn-course-certificates"]
    live = [
        ("Intro to Programming", ["programming-languages"], ["computer-science"], "beginner", False),
        ("Python", ["programming-languages", "data-science"], ["computer-science"], "beginner", False),
        ("Pandas", ["data-analytics"], ["computer-science"], "beginner", False),
        ("Intro to Machine Learning", ["machine-learning"], ["artificial-intelligence", "computer-science"], "beginner", False),
        ("Intermediate Machine Learning", ["machine-learning"], ["artificial-intelligence"], "intermediate", True),
        ("Data Visualization", ["data-analytics"], ["computer-science"], "beginner", True),
        ("Feature Engineering", ["machine-learning"], ["artificial-intelligence"], "intermediate", True),
        ("Intro to SQL", ["databases"], ["computer-science"], "beginner", True),
        ("Advanced SQL", ["databases"], ["computer-science"], "intermediate", True),
        ("Time Series", ["machine-learning", "statistics-probability"], ["artificial-intelligence", "mathematics"], "intermediate", True),
        ("Data Cleaning", ["data-analytics"], ["computer-science"], "intermediate", True),
        ("Intro to AI Ethics", ["artificial-intelligence"], ["artificial-intelligence"], "beginner", True),
        ("Geospatial Analysis", ["data-science"], ["computer-science"], "intermediate", True),
        ("Machine Learning Explainability", ["machine-learning"], ["artificial-intelligence"], "intermediate", True),
        ("Intro to Game AI and Reinforcement Learning", ["machine-learning"], ["artificial-intelligence"], "intermediate", True),
    ]
    out = []
    for name, cats, domains, level, legacy in live:
        out.append(
            R(
                f"Kaggle Learn: {name}",
                "Kaggle",
                "https://www.kaggle.com/learn",
                domains,
                cats,
                level,
                "certificate-of-completion",
                "free",
                "course-quiz",
                "free",
                "about 3–5 hours",
                status="legacy" if legacy else "active",
                notes="Free completion certificate after the course exercises. Kaggle marks many older courses as no longer maintained; exercises may break." if legacy else "Free completion certificate. Kaggle says courses are provided at no cost and certificates are earned on completion. No proctored exam.",
                sources=src,
                extra_labels=["legacy"] if legacy else [],
            )
        )
    return out


def _hackerrank():
    src = [
        "https://www.hackerrank.com/skills-verification",
        "https://help.hackerrank.com/articles/2563639100-introduction-to-certification",
    ]
    skills = [
        ("Problem Solving (Basic)", "beginner", ["algorithms-data-structures"]),
        ("Problem Solving (Intermediate)", "intermediate", ["algorithms-data-structures"]),
        ("Python (Basic)", "beginner", ["programming-languages"]),
        ("Java (Basic)", "beginner", ["programming-languages"]),
        ("JavaScript (Basic)", "beginner", ["programming-languages", "web-development"]),
        ("JavaScript (Intermediate)", "intermediate", ["programming-languages"]),
        ("C# (Basic)", "beginner", ["programming-languages"]),
        ("Go (Basic)", "beginner", ["programming-languages"]),
        ("Go (Intermediate)", "intermediate", ["programming-languages"]),
        ("R (Basic)", "beginner", ["programming-languages", "statistics-probability"]),
        ("R (Intermediate)", "intermediate", ["programming-languages", "statistics-probability"]),
        ("SQL (Basic)", "beginner", ["databases"]),
        ("SQL (Intermediate)", "intermediate", ["databases"]),
        ("SQL (Advanced)", "advanced", ["databases"]),
        ("CSS (Basic)", "beginner", ["web-development"]),
        ("React (Basic)", "intermediate", ["web-development"]),
        ("Angular (Basic)", "intermediate", ["web-development"]),
        ("Angular (Intermediate)", "intermediate", ["web-development"]),
        ("Node (Basic)", "intermediate", ["web-development"]),
        ("Node.js (Intermediate)", "intermediate", ["web-development"]),
        ("REST API (Intermediate)", "intermediate", ["software-engineering"]),
    ]
    out = []
    for name, level, cats in skills:
        domains = ["computer-science"]
        if "statistics-probability" in cats:
            domains.append("mathematics")
        out.append(
            R(
                f"HackerRank {name}",
                "HackerRank",
                "https://www.hackerrank.com/skills-verification",
                domains,
                cats,
                level,
                "skills-certificate",
                "free",
                "timed-coding",
                "free",
                "90 minutes or less",
                notes="Free timed skills test, typically 2–4 questions. Not a webcam-proctored vendor certification. Some tests allow only one attempt. Practice challenges on HackerRank are separate from the test.",
                sources=src,
                extra_labels=["timed-assessment"],
            )
        )
    for name, cats, notes in [
        ("Software Engineer", ["software-engineering", "algorithms-data-structures", "databases"], "Role test covering problem solving, SQL, and REST API."),
        ("Software Engineer Intern", ["software-engineering", "algorithms-data-structures", "databases"], "Role test covering problem solving and SQL."),
        ("Frontend Developer (React)", ["web-development"], "Role test covering React, CSS, and JavaScript."),
    ]:
        out.append(
            R(
                f"HackerRank Role: {name}",
                "HackerRank",
                "https://www.hackerrank.com/skills-verification",
                ["computer-science"],
                cats,
                "intermediate",
                "skills-certificate",
                "free",
                "timed-coding",
                "free",
                "90 minutes or less",
                notes=notes + " Free. Not a proctored industry certification.",
                sources=src,
                extra_labels=["timed-assessment"],
            )
        )
    return out


def _google():
    src = ["https://www.classcentral.com/report/free-google-certifications/", "https://developers.google.com/machine-learning/crash-course"]
    mlcc = [
        ("Introduction to Large Language Models", "beginner", ["generative-ai"], ["artificial-intelligence"], "45 minutes"),
        ("ML Fairness", "intermediate", ["machine-learning"], ["artificial-intelligence"], "1 hour 50 minutes"),
        ("Linear Regression", "intermediate", ["machine-learning", "statistics-probability"], ["artificial-intelligence", "mathematics"], "1 hour 20 minutes"),
        ("Logistic Regression", "intermediate", ["machine-learning", "statistics-probability"], ["artificial-intelligence", "mathematics"], "35 minutes"),
        ("Classification", "intermediate", ["machine-learning"], ["artificial-intelligence"], "1 hour 10 minutes"),
        ("Neural Networks", "intermediate", ["deep-learning"], ["artificial-intelligence"], "1 hour 15 minutes"),
        ("Embeddings", "intermediate", ["deep-learning", "generative-ai"], ["artificial-intelligence"], "45 minutes"),
        ("Datasets, Generalization, and Overfitting", "intermediate", ["machine-learning"], ["artificial-intelligence"], "1 hour 45 minutes"),
        ("Working with Numerical Data", "intermediate", ["data-science"], ["computer-science"], "1 hour 25 minutes"),
        ("Working with Categorical Data", "intermediate", ["data-science"], ["computer-science"], "50 minutes"),
        ("Production ML Systems", "intermediate", ["machine-learning", "devops"], ["artificial-intelligence"], "1 hour 10 minutes"),
    ]
    out = []
    for name, level, cats, domains, duration in mlcc:
        out.append(
            R(
                f"Google Machine Learning Crash Course: {name}",
                "Google",
                "https://developers.google.com/machine-learning/crash-course",
                domains,
                cats,
                level,
                "skill-badge",
                "free",
                "course-quiz",
                "free",
                duration,
                notes="Module quiz badge on the free Machine Learning Crash Course. Not the Google Cloud certification exam.",
                sources=src,
            )
        )
    skills = [
        ("Introduction to Generative AI", ["generative-ai"], ["artificial-intelligence"], "beginner", "45 minutes"),
        ("Introduction to Responsible AI", ["artificial-intelligence"], ["artificial-intelligence"], "beginner", ""),
        ("Introduction to Image Generation", ["generative-ai"], ["artificial-intelligence"], "beginner", ""),
        ("Introduction to Large Language Models (Google Skills)", ["generative-ai"], ["artificial-intelligence"], "beginner", ""),
        ("Attention Mechanism", ["deep-learning"], ["artificial-intelligence"], "intermediate", ""),
        ("Transformer Models and BERT", ["deep-learning", "generative-ai"], ["artificial-intelligence"], "intermediate", ""),
        ("Encoder-Decoder Architecture", ["deep-learning"], ["artificial-intelligence"], "intermediate", ""),
        ("Digital Transformation with Google Cloud", ["cloud-computing"], ["computer-science"], "beginner", "1 hour 15 minutes"),
        ("Introduction to SQL (Google)", ["databases"], ["computer-science"], "beginner", ""),
        ("Build apps with Flutter", ["mobile"], ["computer-science"], "beginner", ""),
        ("Kotlin fundamentals", ["mobile", "programming-languages"], ["computer-science"], "beginner", "3 hours"),
        ("Build a basic Android layout", ["mobile"], ["computer-science"], "beginner", "3 hours"),
        ("Interacting with UI and state (Android)", ["mobile"], ["computer-science"], "beginner", "7 hours"),
        ("Adapt for different screen sizes", ["mobile"], ["computer-science"], "intermediate", "13 hours"),
        ("Navigation in Jetpack Compose", ["mobile"], ["computer-science"], "intermediate", "6 hours"),
        ("Use Room for data persistence", ["mobile", "databases"], ["computer-science"], "intermediate", "6 hours"),
        ("Site Reliability Engineering: Measuring and Managing Reliability", ["devops"], ["computer-science"], "intermediate", ""),
    ]
    for name, cats, domains, level, duration in skills:
        out.append(
            R(
                name,
                "Google Skills",
                "https://www.skills.google/",
                domains,
                cats,
                level,
                "skill-badge",
                "free",
                "course-quiz",
                "free",
                duration,
                notes="Course or skill badge. Hands-on labs spend Google Skills credits. The free tier has included a monthly credit allotment (35 credits cited in late 2026); unlimited labs are a paid plan. This is not a Google Cloud proctored certification.",
                sources=src + ["https://www.classcentral.com/report/free-developer-it-certifications/"],
                extra_labels=["credit-limited-labs"],
            )
        )
    out.append(
        R(
            "Google Analytics Certification",
            "Google Skillshop",
            "https://skillshop.exceedlms.com/student/catalog/list?category_ids=6430-google-analytics",
            ["computer-science"],
            ["data-analytics"],
            "intermediate",
            "skills-certificate",
            "free",
            "final-exam",
            "free",
            notes="Free Skillshop assessment. Marketing-adjacent, included because it is a scored Google certificate used in analytics roles. Not a Cloud certification.",
            sources=["https://www.classcentral.com/report/free-certificates/"],
        )
    )
    return out


def _ibm():
    src = ["https://cognitiveclass.ai/", "https://courses.onl/free-certifications/ibm"]
    cognitive = [
        ("Data Science 101", ["data-science"], "beginner", "11 hours", "certificate-of-completion"),
        ("Data Science Methodology", ["data-science"], "beginner", "4 hours", "skill-badge"),
        ("Data Science Tools", ["data-science"], "beginner", "15 hours", "skill-badge"),
        ("Data Science Fundamentals", ["data-science"], "beginner", "30 hours", "skill-badge"),
        ("Python for Data Science", ["programming-languages", "data-science"], "beginner", "18 hours", "skill-badge"),
        ("Data Analysis with Python", ["data-analytics"], "beginner", "15 hours", "skill-badge"),
        ("Data Visualization with Python", ["data-analytics"], "beginner", "10 hours", "skill-badge"),
        ("Data Visualization with R", ["data-analytics"], "beginner", "", "skill-badge"),
        ("R Essentials", ["programming-languages", "statistics-probability"], "beginner", "", "skill-badge"),
        ("SQL and Relational Databases 101", ["databases"], "beginner", "5 hours", "certificate-of-completion"),
        ("Machine Learning with Python", ["machine-learning"], "beginner", "20 hours", "skill-badge"),
        ("Machine Learning Basics", ["machine-learning"], "beginner", "6 hours 30 minutes", "certificate-of-completion"),
        ("Machine Learning with R", ["machine-learning"], "beginner", "3 hours", "certificate-of-completion"),
        ("Deep Learning Fundamentals", ["deep-learning"], "beginner", "3 hours", "certificate-of-completion"),
        ("Deep Learning Essentials", ["deep-learning"], "intermediate", "", "skill-badge"),
        ("Deep Learning with TensorFlow", ["deep-learning"], "intermediate", "", "skill-badge"),
        ("Computer Vision Hands-on with PyTorch", ["deep-learning"], "advanced", "7 hours 45 minutes", "certificate-of-completion"),
        ("Prompt Engineering for Everyone", ["generative-ai"], "beginner", "5 hours", "certificate-of-completion"),
        ("Text Analytics 101", ["data-science", "generative-ai"], "beginner", "3 hours", "certificate-of-completion"),
        ("Big Data 101", ["data-science"], "beginner", "3 hours", "skill-badge"),
        ("Hadoop 101", ["data-science"], "beginner", "20 hours", "certificate-of-completion"),
        ("Spark Fundamentals I", ["data-science"], "intermediate", "4 hours", "skill-badge"),
        ("Spark Overview for Scala Analytics", ["data-science", "programming-languages"], "intermediate", "", "skill-badge"),
        ("Docker Essentials: A Developer Introduction", ["devops"], "beginner", "3 hours", "certificate-of-completion"),
        ("Introduction to Containers, Kubernetes, and OpenShift", ["devops", "cloud-computing"], "intermediate", "18 hours", "skill-badge"),
        ("Introduction to Cloud", ["cloud-computing"], "beginner", "6 hours", "certificate-of-completion"),
        ("Building Cloud Native and Multicloud Applications", ["cloud-computing"], "beginner", "10 hours", "skill-badge"),
        ("Data Privacy Fundamentals", ["cybersecurity"], "advanced", "3 hours", "certificate-of-completion"),
        ("Fundamentals of Encryption and Quantum-Safe Techniques", ["cybersecurity", "mathematics"], "beginner", "3 hours", "certificate-of-completion"),
        ("Introduction to Open Source", ["software-engineering"], "beginner", "4 hours", "certificate-of-completion"),
        ("Reactive Architecture: Introduction to Reactive Systems", ["software-engineering"], "beginner", "5 hours", "certificate-of-completion"),
        ("DataOps Methodology", ["data-science", "devops"], "intermediate", "", "skill-badge"),
        ("Simplifying Data Pipelines with Apache Kafka", ["data-science"], "intermediate", "", "skill-badge"),
    ]
    out = []
    for name, cats, level, duration, ctype in cognitive:
        domains = ["computer-science"]
        if any(c in cats for c in ("machine-learning", "deep-learning", "generative-ai")):
            domains.append("artificial-intelligence")
        if any(c in cats for c in ("statistics-probability", "mathematics")):
            domains.append("mathematics")
        out.append(
            R(
                name,
                "IBM Cognitive Class",
                "https://cognitiveclass.ai/",
                domains,
                cats,
                level,
                ctype,
                "free",
                "final-exam",
                "free",
                duration,
                passing="Often 70% across review questions and a timed final, when the course states that rule.",
                notes="Cognitive Class course pages list the price as free and offer a certificate of completion and, for many titles, a Credly badge. This is not an IBM professional certification exam.",
                sources=src + ["https://cognitiveclass.ai/badges"],
            )
        )
    skills_url = "https://skillsbuild.org/digital-credentials"
    skills = [
        ("AI Fundamentals: Foundations for Understanding AI", ["artificial-intelligence"], ["artificial-intelligence"], "9 hours", "everyone"),
        ("AI Fundamentals: Language and Vision in AI", ["artificial-intelligence", "deep-learning"], ["artificial-intelligence"], "9 hours", "everyone"),
        ("AI Literacy", ["artificial-intelligence"], ["artificial-intelligence"], "4 hours", "everyone"),
        ("Artificial Intelligence Fundamentals", ["artificial-intelligence", "machine-learning"], ["artificial-intelligence"], "10+ hours", "everyone"),
        ("Craft Precise Prompts for AI Models", ["generative-ai"], ["artificial-intelligence"], "4 hours", "everyone"),
        ("Getting Started with Generative AI", ["generative-ai"], ["artificial-intelligence"], "", "everyone"),
        ("Generative AI Essentials: Using LLMs to Work with Data", ["generative-ai", "data-science"], ["artificial-intelligence"], "", "everyone"),
        ("Generative AI in Action", ["generative-ai"], ["artificial-intelligence"], "", "everyone"),
        ("Make Agentic AI Work for You", ["generative-ai"], ["artificial-intelligence"], "", "everyone"),
        ("Retrieval-Augmented Generation for Enhanced AI Outputs", ["generative-ai"], ["artificial-intelligence"], "", "everyone"),
        ("Team Essentials for Designing AI Solutions", ["artificial-intelligence"], ["artificial-intelligence"], "", "everyone"),
        ("AI-Enabled Applications for Customer Service", ["artificial-intelligence"], ["artificial-intelligence"], "8 hours", "everyone"),
        ("Data Fundamentals", ["data-science"], ["computer-science"], "7 hours", "everyone"),
        ("Data Literacy", ["data-science"], ["computer-science"], "3 hours", "everyone"),
        ("Data Analysis and Insights", ["data-analytics", "machine-learning"], ["computer-science", "artificial-intelligence"], "18 hours", "everyone"),
        ("Data Visualization and Solution Design", ["data-analytics"], ["computer-science"], "15 hours", "everyone"),
        ("Problem Framing and Data Analysis Planning", ["data-science"], ["computer-science"], "", "everyone"),
        ("Analyze Open Data Sets with Python", ["data-science", "programming-languages"], ["computer-science"], "65+ hours", "npo-partner"),
        ("Cloud Computing Fundamentals", ["cloud-computing"], ["computer-science"], "10 hours", "everyone"),
        ("Cloud Computing and Virtualization", ["cloud-computing"], ["computer-science"], "10 hours", "npo-partner"),
        ("Cybersecurity Fundamentals", ["cybersecurity"], ["computer-science"], "7.5 hours", "everyone"),
        ("IT Security and Compliance", ["cybersecurity"], ["computer-science"], "", "everyone"),
        ("Conduct a Vulnerability Report of a Website", ["cybersecurity"], ["computer-science"], "268+ hours", "npo-partner"),
        ("Information Technology Fundamentals", ["computer-science-fundamentals"], ["computer-science"], "", "everyone"),
        ("Hardware Components and Troubleshooting", ["computer-science-fundamentals"], ["computer-science"], "", "everyone"),
        ("Software and Operating Systems", ["computer-science-fundamentals"], ["computer-science"], "", "everyone"),
        ("Network Protocol and Configuration", ["computer-science-fundamentals"], ["computer-science"], "", "everyone"),
        ("Web Development Fundamentals", ["web-development"], ["computer-science"], "", "everyone"),
        ("Front-End Web Development", ["web-development"], ["computer-science"], "", "everyone"),
        ("Interactive Front-End Development", ["web-development"], ["computer-science"], "", "everyone"),
        ("Responsive Web Page Development", ["web-development"], ["computer-science"], "", "everyone"),
        ("Back-End Development", ["web-development"], ["computer-science"], "12 hours", "npo-partner"),
        ("Web Development with Python", ["web-development", "programming-languages"], ["computer-science"], "", "everyone"),
        ("Web Application Testing and Deployment", ["software-engineering", "web-development"], ["computer-science"], "", "everyone"),
        ("Integration of Databases", ["databases"], ["computer-science"], "", "everyone"),
        ("IBM SkillsBuild IT Support Technician Certificate", ["computer-science-fundamentals"], ["computer-science"], "about 70 hours", "everyone"),
        ("IBM SkillsBuild Software Engineering for Web Developers Certificate", ["software-engineering", "web-development"], ["computer-science"], "85+ hours", "everyone"),
        ("Quantum Enigmas", ["quantum-computing", "mathematics"], ["computer-science", "mathematics"], "", "everyone"),
        ("Explore Emerging Tech", ["computer-science-fundamentals"], ["computer-science"], "", "everyone"),
        ("Digital Literacy", ["computer-science-fundamentals"], ["computer-science"], "4.5 hours", "everyone"),
        ("Enterprise Design Thinking Practitioner", ["software-engineering"], ["computer-science"], "3 hours", "everyone"),
        ("User Experience Design Fundamentals", ["software-engineering"], ["computer-science"], "", "everyone"),
        ("Agile Explorer", ["software-engineering"], ["computer-science"], "7 hours", "everyone"),
        ("Project Management Fundamentals", ["software-engineering"], ["computer-science"], "", "everyone"),
    ]
    for name, cats, domains, duration, audience in skills:
        out.append(
            R(
                name,
                "IBM SkillsBuild",
                skills_url,
                domains,
                cats,
                "beginner",
                "skill-badge" if "Certificate" not in name else "certificate-of-completion",
                "free",
                "course-quiz",
                "free",
                duration,
                passing="Credly badges often require about 80% on the end assessment when the activity states a score.",
                audience=audience,
                notes="Free digital credential on Credly. Items marked for learners working with a nonprofit partner are not open as a fully public self-serve path. Not an IBM professional certification exam sold through Pearson.",
                sources=["https://skillsbuild.org/digital-credentials"],
                extra_labels=["credly"] + (["restricted-audience"] if audience != "everyone" else []),
            )
        )
    return out


def _cisco():
    src = ["https://www.netacad.com/", "https://www.classcentral.com/report/free-developer-it-certifications/"]
    rows = [
        ("Introduction to Cybersecurity", ["cybersecurity"], "beginner", "6 hours"),
        ("Cybersecurity Essentials", ["cybersecurity"], "beginner", "30 hours"),
        ("Junior Cybersecurity Analyst career path", ["cybersecurity"], "beginner", "120 hours"),
        ("Endpoint Security", ["cybersecurity"], "beginner", "27 hours"),
        ("Network Defense", ["cybersecurity"], "beginner", "27 hours"),
        ("Cyber Threat Management", ["cybersecurity"], "beginner", "16 hours"),
        ("Ethical Hacker", ["cybersecurity"], "intermediate", "70 hours"),
        ("Introduction to Modern AI", ["artificial-intelligence"], "beginner", "6 hours"),
        ("Introduction to Data Science", ["data-science"], "beginner", "6 hours"),
        ("Data Science Essentials with Python", ["data-science", "programming-languages"], "intermediate", "40 hours"),
        ("Data Analytics Essentials", ["data-analytics"], "beginner", "30 hours"),
        ("Python Essentials 1", ["programming-languages"], "beginner", "30 hours"),
        ("Python Essentials 2", ["programming-languages"], "intermediate", "40 hours"),
        ("C++ Essentials 1 (CPA: Programming Essentials in C++)", ["programming-languages"], "beginner", "42 hours"),
        ("JavaScript Essentials 1", ["programming-languages", "web-development"], "beginner", "40 hours"),
        ("JavaScript Essentials 2", ["web-development"], "intermediate", "50 hours"),
        ("HTML Essentials", ["web-development"], "beginner", "30 hours"),
        ("CSS Essentials", ["web-development"], "beginner", "30 hours"),
        ("NDG Linux Unhatched", ["computer-science-fundamentals"], "beginner", "8 hours"),
        ("NDG Linux Essentials", ["computer-science-fundamentals"], "intermediate", "70 hours"),
        ("Introduction to IoT", ["computer-science-fundamentals"], "beginner", ""),
    ]
    out = []
    for name, cats, level, duration in rows:
        domains = ["computer-science"]
        if "artificial-intelligence" in cats:
            domains = ["artificial-intelligence", "computer-science"]
        out.append(
            R(
                f"Cisco Networking Academy: {name}",
                "Cisco Networking Academy",
                "https://www.netacad.com/",
                domains,
                cats,
                level,
                "skill-badge",
                "free",
                "course-quiz",
                "free",
                duration,
                notes="Free self-paced Networking Academy course with a digital badge when you meet the course score. Cisco Certified Support Technician and CCNA exams are separate and paid.",
                sources=src,
            )
        )
    return out


def _microsoft():
    src = ["https://learn.microsoft.com/credentials/applied-skills/", "https://learn.microsoft.com/en-us/credentials/"]
    trophies = [
        ("AI concepts for developers and technology professionals", ["artificial-intelligence"], ["artificial-intelligence"], "3 hours 51 minutes"),
        ("Introduction to machine learning operations (MLOps)", ["machine-learning", "devops"], ["artificial-intelligence"], "1 hour 58 minutes"),
        ("Create machine learning models", ["machine-learning"], ["artificial-intelligence"], "6 hours 19 minutes"),
        ("Prepare and visualize data with Microsoft Power BI", ["data-analytics"], ["computer-science"], "8 hours 12 minutes"),
        ("Get started with Microsoft data analytics", ["data-analytics"], ["computer-science"], "1 hour 28 minutes"),
        ("Get started with data engineering on Azure", ["data-science", "cloud-computing"], ["computer-science"], "56 minutes"),
        ("Introduction to Git", ["software-engineering"], ["computer-science"], "1 hour 26 minutes"),
        ("Introduction to GitHub", ["software-engineering"], ["computer-science"], "1 hour 38 minutes"),
        ("Automate development tasks by using GitHub Actions", ["devops"], ["computer-science"], "49 minutes"),
        ("Build continuous integration workflows by using GitHub Actions", ["devops"], ["computer-science"], "1 hour 21 minutes"),
        ("Create and publish custom GitHub actions", ["devops"], ["computer-science"], "26 minutes"),
        ("Describe cloud concepts", ["cloud-computing"], ["computer-science"], "56 minutes"),
        ("Describe Azure architecture and services", ["cloud-computing"], ["computer-science"], "2 hours 48 minutes"),
        ("Describe Azure management and governance", ["cloud-computing"], ["computer-science"], "1 hour 21 minutes"),
        ("Introduction to security, compliance, and identity concepts", ["cybersecurity"], ["computer-science"], "1 hour 37 minutes"),
        ("Introduction to Microsoft security solutions", ["cybersecurity"], ["computer-science"], "3 hours 49 minutes"),
        ("Build web apps with Blazor", ["web-development"], ["computer-science"], "4 hours 22 minutes"),
        ("Build web apps with ASP.NET Core for beginners", ["web-development"], ["computer-science"], "3 hours"),
        ("Learn the basics of web accessibility", ["web-development"], ["computer-science"], "15 minutes"),
        ("Build mobile and desktop apps with .NET MAUI", ["mobile"], ["computer-science"], "6 hours 39 minutes"),
        ("AZ-400: Implement CI with Azure Pipelines and GitHub Actions", ["devops"], ["computer-science"], "6 hours 36 minutes"),
        ("Active Directory Domain Services", ["cybersecurity", "computer-science-fundamentals"], ["computer-science"], "4 hours 35 minutes"),
    ]
    out = []
    for name, cats, domains, duration in trophies:
        out.append(
            R(
                f"Microsoft Learn: {name}",
                "Microsoft Learn",
                "https://learn.microsoft.com/training/",
                domains,
                cats,
                "beginner" if "AZ-400" not in name else "advanced",
                "skill-badge",
                "free",
                "course-quiz",
                "free",
                duration,
                notes="Profile badge or learning-path trophy. Microsoft calls these achievements, not certifications. The related role-based exam, if any, is paid. Some sandboxes can bill an Azure subscription.",
                sources=src,
            )
        )
    applied = [
        "Build an agent in Microsoft Copilot Studio",
        "Secure AI solutions in the cloud",
        "Build AI-powered solutions by using Azure Database for PostgreSQL",
        "Accelerate app development by using GitHub Copilot",
        "Implement a Real-Time Intelligence solution with Microsoft Fabric",
        "Generate reports by using AI research agents",
        "Streamline business workflows with AI chat",
        "Configure secure access to your workloads using Azure networking",
        "Secure storage for Azure Files and Azure Blob Storage",
        "Deploy and configure Azure Monitor",
        "Implement security through a pipeline using Azure DevOps",
        "Automate Azure Load Testing by using GitHub Actions",
        "Migrate SQL Server workloads to Azure SQL Database",
        "Deploy cloud-native apps using Azure Container Apps",
        "Develop data-driven applications by using Azure SQL Database",
        "Create and manage canvas apps with Power Apps",
        "Create and manage automated processes by using Power Automate",
        "Defend against cyberthreats with Microsoft Defender XDR",
    ]
    for name in applied:
        cats = ["cloud-computing"]
        domains = ["computer-science"]
        if any(w in name for w in ("AI", "agent", "Copilot", "reports")):
            cats = ["generative-ai", "cloud-computing"]
            domains = ["artificial-intelligence", "computer-science"]
        elif "security" in name.lower() or "Defender" in name or "Monitor" in name:
            cats = ["cybersecurity", "cloud-computing"]
        elif "SQL" in name or "PostgreSQL" in name or "Fabric" in name:
            cats = ["databases", "data-science"]
        out.append(
            R(
                f"Microsoft Applied Skills: {name}",
                "Microsoft",
                "https://learn.microsoft.com/credentials/applied-skills/",
                domains,
                cats,
                "intermediate",
                "microcredential",
                "free",
                "hands-on-lab",
                "free",
                "30–45 minute lab",
                notes="Free graded lab in a live Microsoft environment. Not webcam-proctored. Applied Skills do not expire. Several AI labs were retired during 2026; confirm the lab is still offered before you start. Retake wait is commonly 72 hours.",
                sources=src + ["https://learn.microsoft.com/en-us/credentials/support/credential-retirement"],
                extra_labels=["hands-on-lab"],
                status="confirm",
            )
        )
    exams = [
        ("Azure Fundamentals (AZ-900)", ["cloud-computing"], ["computer-science"], "beginner", "US$99", "Fundamentals exams have not expired."),
        ("Azure AI Fundamentals (AI-901)", ["artificial-intelligence", "cloud-computing"], ["artificial-intelligence", "computer-science"], "beginner", "US$99", "AI-901 replaced AI-900, which retired on 30 June 2026."),
        ("Azure Data Fundamentals (DP-900)", ["data-science", "cloud-computing"], ["computer-science"], "beginner", "US$99 fundamentals band", "Confirm the current exam code and fee. Fundamentals-tier Microsoft exams were US$99 in November 2026."),
        ("Security, Compliance, and Identity Fundamentals (SC-900)", ["cybersecurity"], ["computer-science"], "beginner", "US$99 fundamentals band", "Confirm current fee."),
        ("Azure Administrator Associate (AZ-104)", ["cloud-computing"], ["computer-science"], "intermediate", "US$165", "Role-based certifications expire and renew with a free online assessment."),
        ("Azure Developer Associate (AZ-204)", ["cloud-computing", "software-engineering"], ["computer-science"], "intermediate", "US$165 associate band", "Confirm current fee. Renewal assessment is free."),
        ("Azure AI Engineer Associate (AI-102)", ["artificial-intelligence", "cloud-computing"], ["artificial-intelligence"], "intermediate", "associate band", "Confirm the live exam code. Several AI associate exams were reshuffled in 2026."),
        ("Azure Data Scientist Associate (DP-100)", ["machine-learning", "cloud-computing"], ["artificial-intelligence"], "intermediate", "associate band", "Confirm the exam is still offered."),
        ("Power BI Data Analyst Associate (PL-300)", ["data-analytics"], ["computer-science"], "intermediate", "associate band", "Confirm current fee."),
        ("GitHub Foundations", ["software-engineering", "devops"], ["computer-science"], "beginner", "paid", "Microsoft/GitHub proctored foundations exam. Training on Learn is free."),
        ("GitHub Copilot", ["generative-ai", "software-engineering"], ["artificial-intelligence", "computer-science"], "intermediate", "paid", "Proctored exam. Applied Skills lab for Copilot is a separate free credential."),
    ]
    for name, cats, domains, level, fee, notes in exams:
        out.append(
            R(
                name,
                "Microsoft",
                "https://learn.microsoft.com/credentials/",
                domains,
                cats,
                level,
                "proctored-certification",
                "free-learning-paid-exam",
                "proctored",
                "paid",
                proctored=True,
                fee_note=fee,
                notes="Microsoft Learn training and practice assessments are free. " + notes + " Student pricing exists in some countries and has excluded India and China.",
                sources=["https://getyourcert.org/guides/free-cloud-certifications"],
                extra_labels=["industry-certification", "free-training"],
            )
        )
    return out


def _aws():
    src = [
        "https://aws.amazon.com/blogs/training-and-certification/microcredentials-from-aws-are-now-free-heres-why-that-matters/",
        "https://getyourcert.org/guides/free-cloud-certifications",
    ]
    out = []
    for name, cats in [
        ("Getting Started with Storage", ["cloud-computing"]),
        ("Getting Started with Compute", ["cloud-computing"]),
        ("Getting Started with Networking", ["cloud-computing"]),
        ("Getting Started with Databases", ["databases", "cloud-computing"]),
        ("Getting Started with Cloud Operations", ["devops", "cloud-computing"]),
    ]:
        out.append(
            R(
                f"AWS Educate: {name}",
                "AWS Educate",
                "https://aws.amazon.com/education/awseducate/",
                ["computer-science"],
                cats,
                "beginner",
                "skill-badge",
                "free",
                "course-quiz",
                "free",
                notes="Free AWS Educate badge. Open from age 13 with an email address. Not an AWS Certification.",
                sources=src,
            )
        )
    for name, cats, domains in [
        ("AWS Serverless Demonstrated", ["cloud-computing", "software-engineering"], ["computer-science"]),
        ("AWS Agentic AI Demonstrated", ["generative-ai", "cloud-computing"], ["artificial-intelligence", "computer-science"]),
        ("AWS Application Networking Demonstrated", ["cloud-computing"], ["computer-science"]),
        ("AWS Incident Response Demonstrated", ["cybersecurity", "cloud-computing"], ["computer-science"]),
        ("AWS Securing Agent Identities Demonstrated", ["cybersecurity", "generative-ai"], ["artificial-intelligence", "computer-science"]),
        ("AWS Databases for Agentic AI Demonstrated", ["databases", "generative-ai"], ["artificial-intelligence", "computer-science"]),
    ]:
        out.append(
            R(
                name,
                "AWS",
                "https://skillbuilder.aws/",
                domains,
                cats,
                "intermediate",
                "microcredential",
                "free",
                "hands-on-lab",
                "free",
                notes="Hands-on microcredential in a live AWS environment. Free without a Skill Builder subscription since 23 April 2026. Credly badge. Not the multiple-choice AWS Certification.",
                sources=src,
                extra_labels=["hands-on-lab", "credly"],
            )
        )
    exams = [
        ("AWS Certified Cloud Practitioner (CLF-C02)", ["cloud-computing"], ["computer-science"], "beginner", "US$100", "65 questions, 90 minutes, passing score 700."),
        ("AWS Certified AI Practitioner (AIF-C01)", ["artificial-intelligence", "cloud-computing"], ["artificial-intelligence"], "beginner", "US$100", "Foundational exam. A 2026 discount ended 30 September 2026."),
        ("AWS Certified Solutions Architect – Associate", ["cloud-computing"], ["computer-science"], "intermediate", "US$150", ""),
        ("AWS Certified Developer – Associate", ["cloud-computing", "software-engineering"], ["computer-science"], "intermediate", "US$150", ""),
        ("AWS Certified SysOps Administrator – Associate", ["cloud-computing", "devops"], ["computer-science"], "intermediate", "US$150", ""),
        ("AWS Certified Data Engineer – Associate", ["data-science", "cloud-computing"], ["computer-science"], "intermediate", "US$150", ""),
        ("AWS Certified Machine Learning Engineer – Associate", ["machine-learning", "cloud-computing"], ["artificial-intelligence"], "intermediate", "US$150 associate band", "Confirm the live exam name and fee."),
        ("AWS Certified Solutions Architect – Professional", ["cloud-computing"], ["computer-science"], "advanced", "US$300", "Professional and specialty exams were listed at US$300 in late 2026 roundups."),
        ("AWS Certified Machine Learning – Specialty", ["machine-learning"], ["artificial-intelligence"], "advanced", "US$300", "Confirm the exam has not been retired in favor of the associate engineer exam."),
        ("AWS Certified Security – Specialty", ["cybersecurity", "cloud-computing"], ["computer-science"], "advanced", "US$300", ""),
    ]
    for name, cats, domains, level, fee, notes in exams:
        out.append(
            R(
                name,
                "AWS",
                "https://aws.amazon.com/certification/",
                domains,
                cats,
                level,
                "proctored-certification",
                "free-learning-paid-exam",
                "proctored",
                "paid",
                proctored=True,
                fee_note=fee,
                notes=("Skill Builder free tier and exam guides are free. " + notes + " Passing one exam has earned a 50% voucher for the next. Verified students can earn a foundational voucher through AWS Student Rewards after 21 badges; the offer is not in every country.").strip(),
                sources=src,
                extra_labels=["industry-certification", "free-training", "student-voucher"],
            )
        )
    return out


def _oracle():
    src = [
        "https://blogs.oracle.com/oracleuniversity/oci-certification-learning-paths-and-exams-2026-updates-now-available",
        "https://mylearn.oracle.com/ou/story/163512",
    ]
    free = [
        ("OCI Foundations Associate", ["cloud-computing"], ["computer-science"], "beginner"),
        ("OCI AI Foundations Associate (1Z0-1122-26)", ["artificial-intelligence", "cloud-computing"], ["artificial-intelligence", "computer-science"], "beginner"),
        ("Oracle Agentic AI Foundations Associate (1Z0-1157-26)", ["generative-ai"], ["artificial-intelligence"], "intermediate"),
        ("Oracle AI Database Foundations Associate", ["databases", "artificial-intelligence"], ["computer-science", "artificial-intelligence"], "beginner"),
        ("Oracle Multicloud Foundations Associate", ["cloud-computing"], ["computer-science"], "beginner"),
        ("OCI Architect Associate", ["cloud-computing"], ["computer-science"], "intermediate"),
        ("Oracle AI Agent Studio for Fusion Applications Foundations Associate", ["generative-ai"], ["artificial-intelligence"], "beginner"),
        ("Oracle Data Center Operations Foundations Associate", ["cloud-computing"], ["computer-science"], "beginner"),
    ]
    out = []
    for name, cats, domains, level in free:
        out.append(
            R(
                name,
                "Oracle",
                "https://mylearn.oracle.com/",
                domains,
                cats,
                level,
                "proctored-certification",
                "free",
                "proctored",
                "free",
                proctored=True,
                duration="about 60 minutes for foundations exams",
                passing="Agentic AI Foundations was described as 40 questions and 65% to pass. Confirm the score for other exams inside MyLearn.",
                notes="Oracle University said in August 2026 that every Foundations certification stays free, and that OCI Architect Associate became free as well. Exams use online proctoring (webcam, government ID, proctoring browser extension). OCI certifications are valid for 24 months. Professional-level courses moved to paid access.",
                sources=src,
                extra_labels=["industry-certification", "free-exam"],
            )
        )
    out.append(
        R(
            "Java Foundations (1Z0-811)",
            "Oracle",
            "https://mylearn.oracle.com/ou/exam/java-foundations-1z0-811/117252/110680/170389",
            ["computer-science"],
            ["programming-languages"],
            "beginner",
            "proctored-certification",
            "free-learning-paid-exam",
            "proctored",
            "paid",
            proctored=True,
            notes="The Java Foundations learning path can be started for free and may award an explorer badge. The 1Z0-811 exam itself is a paid attempt. Confirm the current voucher price on MyLearn.",
            sources=src,
            extra_labels=["industry-certification", "free-training"],
            fee_note="paid; confirm on MyLearn",
        )
    )
    out.append(
        R(
            "Java SE Developer Professional",
            "Oracle",
            "https://mylearn.oracle.com/",
            ["computer-science"],
            ["programming-languages"],
            "intermediate",
            "proctored-certification",
            "free-learning-paid-exam",
            "proctored",
            "paid",
            proctored=True,
            notes="Professional Java SE exams (recent codes include 1Z0-830 for SE 21 and 1Z0-831 for SE 25) are paid. Free Java explorer content is not this credential.",
            sources=["https://mylearn.oracle.com/story/105037"],
            extra_labels=["industry-certification"],
            fee_note="paid; confirm on MyLearn",
        )
    )
    return out


def _saylor():
    src = ["https://www.saylor.org/CourseCatalog", "https://support.saylor.org/hc/en-us/articles/23586212781844-FAQ-General"]
    rows = [
        ("Introduction to Programming II", ["programming-languages", "computer-science-fundamentals"], ["computer-science"], "intermediate", False),
        ("Introduction to Python (CS105)", ["programming-languages"], ["computer-science"], "beginner", True),
        ("C++ Programming", ["programming-languages"], ["computer-science"], "beginner", False),
        ("Bitcoin for Developers I (CS120)", ["computer-science-fundamentals"], ["computer-science"], "intermediate", False),
        ("Discrete Structures (CS202)", ["discrete-mathematics", "computer-science-fundamentals"], ["computer-science", "mathematics"], "intermediate", False),
        ("Building with Artificial Intelligence (CS205)", ["artificial-intelligence"], ["artificial-intelligence", "computer-science"], "beginner", False),
        ("Fundamentals of Machine Learning (CS207)", ["machine-learning"], ["artificial-intelligence"], "intermediate", False),
        ("Python for Data Science (CS250)", ["data-science", "programming-languages"], ["computer-science", "artificial-intelligence"], "intermediate", False),
        ("Computer Architecture", ["computer-science-fundamentals"], ["computer-science"], "intermediate", False),
        ("Software Engineering", ["software-engineering"], ["computer-science"], "intermediate", False),
        ("Operating Systems", ["computer-science-fundamentals"], ["computer-science"], "intermediate", False),
        ("Computer Communications and Networks", ["computer-science-fundamentals"], ["computer-science"], "intermediate", False),
        ("Information Security (CS406)", ["cybersecurity"], ["computer-science"], "intermediate", True),
        ("Introduction to HTML and CSS", ["web-development"], ["computer-science"], "beginner", False),
        ("Introduction to R Programming", ["programming-languages", "statistics-probability"], ["computer-science", "mathematics"], "beginner", False),
        ("Introduction to Business Intelligence and Analytics", ["data-analytics"], ["computer-science"], "intermediate", False),
        ("Management Information Systems", ["computer-science-fundamentals"], ["computer-science"], "beginner", False),
        ("Foundations of Real World Math", ["mathematics"], ["mathematics"], "beginner", False),
        ("Real World Math: Algebra", ["mathematics"], ["mathematics"], "beginner", False),
        ("Real World Math: Geometry", ["mathematics"], ["mathematics"], "beginner", False),
        ("Introduction to Statistics", ["statistics-probability"], ["mathematics"], "beginner", False),
        ("Business Statistics", ["statistics-probability"], ["mathematics"], "beginner", False),
        ("Introduction to Critical Thinking and Logic (PHIL102)", ["discrete-mathematics"], ["mathematics", "computer-science"], "beginner", True),
        ("Communicating with Data", ["data-analytics", "statistics-probability"], ["mathematics", "computer-science"], "beginner", False),
        ("General Knowledge for Teachers – Math", ["mathematics"], ["mathematics"], "beginner", False),
    ]
    out = []
    for name, cats, domains, level, proctored in rows:
        out.append(
            R(
                f"Saylor: {name}",
                "Saylor University",
                "https://www.saylor.org/CourseCatalog",
                domains,
                cats,
                level,
                "certificate-of-completion",
                "free",
                "final-exam",
                "free",
                proctored=proctored,
                passing="Usually 70% on the Certificate Final Exam.",
                notes="Tuition and the completion certificate are free. "
                + (
                    "This course is in Saylor's free proctoring pilot."
                    if proctored
                    else "Most certificate exams are unproctored."
                )
                + " An optional ACE credit exam, where the course has one, is a separate paid proctored program (Saylor Direct Credit).",
                sources=src,
                extra_labels=["academic", "optional-paid-upgrade"] + (["proctored"] if proctored else []),
            )
        )
    return out


def _math_vendors():
    src_mw = ["https://www.classcentral.com/report/free-certificates/"]
    matlab = [
        "MATLAB Onramp",
        "Machine Learning Onramp",
        "Deep Learning Onramp",
        "Reinforcement Learning Onramp",
        "Statistics Onramp",
        "Optimization Onramp",
        "Computer Vision Onramp",
        "Image Processing Onramp",
        "Curve Fitting Onramp",
        "Signal Processing Onramp",
        "Object-Oriented Programming Onramp",
        "Simulink Onramp",
        "Control Design Onramp with Simulink",
        "Stateflow Onramp",
        "App Building Onramp",
        "System Composer Onramp",
        "Circuit Simulation Onramp",
        "Wireless Communications Onramp",
        "Simscape Onramp",
        "Power Systems Simulation Onramp",
    ]
    out = []
    for name in matlab:
        cats = ["programming-languages"]
        domains = ["computer-science"]
        if "Machine Learning" in name or "Deep" in name or "Reinforcement" in name or "Computer Vision" in name:
            cats = ["machine-learning"]
            domains = ["artificial-intelligence", "computer-science"]
        elif name in ("Statistics Onramp", "Optimization Onramp", "Curve Fitting Onramp"):
            cats = ["statistics-probability", "mathematics"]
            domains = ["mathematics", "computer-science"]
        elif "Image" in name or "Signal" in name:
            cats = ["data-science"]
            domains = ["computer-science", "mathematics"]
        out.append(
            R(
                name,
                "MathWorks",
                "https://matlabacademy.mathworks.com/",
                domains,
                cats,
                "beginner",
                "certificate-of-completion",
                "free",
                "course-quiz",
                "free",
                notes="Free MATLAB Academy certificate of completion and progress report. Requires a MathWorks account. Not a proctored exam.",
                sources=src_mw,
            )
        )
    wolfram = [
        ("Introduction to Wolfram Language", ["programming-languages"], ["computer-science", "mathematics"]),
        ("Programming Fundamentals of Wolfram Language", ["programming-languages"], ["computer-science"]),
        ("Introduction to Machine Learning (Wolfram U)", ["machine-learning"], ["artificial-intelligence"]),
        ("Introduction to Neural Networks in Wolfram Language", ["deep-learning"], ["artificial-intelligence"]),
        ("Visual Explorations in Data Science", ["data-science"], ["computer-science"]),
        ("Data Visualization with Wolfram Language", ["data-analytics"], ["computer-science"]),
        ("Multiparadigm Data Science", ["data-science"], ["computer-science", "mathematics"]),
        ("Introduction to Image Processing", ["data-science"], ["computer-science"]),
        ("Signals, Systems and Signal Processing", ["mathematics", "computer-science-fundamentals"], ["mathematics", "computer-science"]),
        ("Computational Xplorations", ["mathematics", "programming-languages"], ["mathematics", "computer-science"]),
    ]
    for name, cats, domains in wolfram:
        out.append(
            R(
                name,
                "Wolfram U",
                "https://www.wolfram.com/wolfram-u/",
                domains,
                cats,
                "beginner",
                "certificate-of-completion",
                "free",
                "course-quiz",
                "free",
                notes="Wolfram U lists dozens of free courses with a certificate of completion. Confirm the specific course still includes a free certificate; some instructor-led sessions are scheduled.",
                sources=["https://www.classcentral.com/report/free-developer-it-certifications/"],
                status="confirm",
            )
        )
    out.append(
        R(
            "Linear Algebra Essentials",
            "WorldQuant University",
            "https://www.wqu.edu/programs/essential-courses",
            ["mathematics", "artificial-intelligence"],
            ["linear-algebra", "machine-learning"],
            "beginner",
            "certificate-of-completion",
            "free",
            "course-quiz",
            "free",
            notes="Free, self-paced, with a certificate and a shareable badge. Six modules. No application fee.",
            sources=["https://www.wqu.edu/programs/essential-courses"],
        )
    )
    out.append(
        R(
            "Statistics Essentials",
            "WorldQuant University",
            "https://www.wqu.edu/programs/essential-courses",
            ["mathematics"],
            ["statistics-probability"],
            "beginner",
            "certificate-of-completion",
            "free",
            "course-quiz",
            "free",
            notes="Free certificate and digital badge. Seven modules. Linear algebra recommended first.",
            sources=["https://www.wqu.edu/programs/essential-courses"],
        )
    )
    out.append(
        R(
            "Python Essentials",
            "WorldQuant University",
            "https://www.wqu.edu/programs/essential-courses",
            ["computer-science"],
            ["programming-languages", "data-science"],
            "beginner",
            "certificate-of-completion",
            "free",
            "course-quiz",
            "free",
            notes="Free certificate and digital badge. Ten modules through NumPy and Matplotlib. No coding experience required.",
            sources=["https://www.wqu.edu/programs/essential-courses"],
        )
    )
    return out


def _openlearn():
    src = ["https://www.open.edu/openlearn/get-started/frequently-asked-questions/understanding-statements-participation"]
    rows = [
        ("Number theory", "https://www.open.edu/openlearn/science-maths-technology/number-theory/content-section-0", ["discrete-mathematics", "mathematics"], ["mathematics"], "intermediate", "16 hours"),
        ("Introduction to computational thinking", "https://www.open.edu/openlearn/science-maths-technology/free-courses", ["computer-science-fundamentals", "algorithms-data-structures"], ["computer-science"], "intermediate", "12 hours"),
        ("Introduction to quantum computing", "https://www.open.edu/openlearn/science-maths-technology/free-courses", ["quantum-computing"], ["computer-science", "mathematics"], "advanced", "8 hours"),
        ("Introduction to differentiation", "https://www.open.edu/openlearn/science-maths-technology/free-courses", ["mathematics"], ["mathematics"], "beginner", "18 hours"),
        ("Introduction to complex analysis", "https://www.open.edu/openlearn/science-maths-technology/free-courses", ["mathematics"], ["mathematics"], "advanced", "12 hours"),
        ("Point estimation", "https://www.open.edu/openlearn/science-maths-technology/free-courses", ["statistics-probability"], ["mathematics"], "intermediate", "10 hours"),
        ("Interpreting data: boxplots and tables", "https://www.open.edu/openlearn/science-maths-technology/free-courses", ["statistics-probability"], ["mathematics"], "intermediate", "16 hours"),
        ("Succeed with maths: part 1", "https://www.open.edu/openlearn/science-maths-technology/free-courses", ["mathematics"], ["mathematics"], "beginner", "24 hours"),
        ("Everyday maths 1", "https://www.open.edu/openlearn/science-maths-technology/free-courses", ["mathematics"], ["mathematics"], "beginner", "48 hours"),
    ]
    out = []
    for name, url, cats, domains, level, duration in rows:
        out.append(
            R(
                f"OpenLearn: {name}",
                "The Open University (OpenLearn)",
                url,
                domains,
                cats,
                level,
                "statement-of-participation",
                "free",
                "course-quiz",
                "free",
                duration,
                notes="Free Statement of Participation after you view the material and complete quizzes while enrolled. Not formal university credit. Some 24-hour OpenLearn courses also award a digital badge. The catalog URL is used where a stable course path was not re-fetched.",
                sources=src,
                extra_labels=["academic"],
                status="confirm" if url.endswith("free-courses") else "active",
            )
        )
    return out


def _mongodb():
    src = ["https://learn.mongodb.com/skills", "https://www.mongodb.com/students"]
    badges = [
        ("MongoDB Overview", "foundational", "60 minutes", ["databases"]),
        ("Relational to Document Model", "foundational", "75 minutes", ["databases"]),
        ("AI Data Strategy with MongoDB", "foundational", ["generative-ai", "databases"]),
        ("Building an App with Code Agents and MongoDB", "foundational", ["generative-ai", "software-engineering"]),
        ("AI-Powered Search with MongoDB Vector Search", "intermediate", ["generative-ai", "databases"]),
        ("Building RAG Apps Using MongoDB", "intermediate", ["generative-ai"]),
        ("CRUD Operations in MongoDB", "foundational", ["databases"]),
        ("MongoDB Aggregation Fundamentals", "intermediate", ["databases", "data-analytics"]),
        ("Search Fundamentals", "intermediate", ["databases"]),
        ("Schema Design Patterns and Anti-patterns", "intermediate", ["databases"]),
        ("Advanced Schema Patterns and Anti-patterns", "advanced", ["databases"]),
        ("Cluster Reliability", "intermediate", ["databases", "devops"]),
    ]
    out = []
    for row in badges:
        name, level, rest = row[0], row[1], row[2:]
        if len(rest) == 2:
            duration, cats = rest
        else:
            duration, cats = "", rest[0]
        domains = ["computer-science"]
        if "generative-ai" in cats:
            domains.append("artificial-intelligence")
        out.append(
            R(
                f"MongoDB Skill: {name}",
                "MongoDB University",
                "https://learn.mongodb.com/skills",
                domains,
                cats,
                level if level != "foundational" else "beginner",
                "skill-badge",
                "free",
                "course-quiz",
                "free",
                duration if isinstance(duration, str) else "",
                passing="10-question skill check.",
                notes="Free Credly skill badge. The associate certification exams are separate and paid for the general public.",
                sources=src,
                extra_labels=["credly"],
            )
        )
    for name in [
        "MongoDB Associate Developer",
        "MongoDB Associate Data Modeler",
        "MongoDB Associate Atlas Administrator",
    ]:
        out.append(
            R(
                name,
                "MongoDB",
                "https://learn.mongodb.com/",
                ["computer-science"],
                ["databases"],
                "intermediate",
                "proctored-certification",
                "free-learning-paid-exam",
                "proctored",
                "paid",
                proctored=True,
                fee_note="about US$150; free voucher for verified GitHub Student Developer Pack students",
                notes="University courses and skill badges are free. The associate exam is paid. MongoDB's student page describes a free certification voucher worth $150 through the GitHub Student Developer Pack after the learning path.",
                sources=src,
                extra_labels=["industry-certification", "student-voucher", "free-training"],
            )
        )
    return out


def _security():
    src = ["https://training.fortinet.com/"]
    out = []
    for name, level, duration in [
        ("Fortinet NSE 1: Cybersecurity and Cloud Fundamentals", "beginner", "11 hours"),
        ("Fortinet NSE 2: Introduction to Next Generation Firewall", "beginner", "2 hours"),
        ("Fortinet NSE 3: FortiGate Operator", "intermediate", "8 hours"),
    ]:
        out.append(
            R(
                name,
                "Fortinet",
                "https://training.fortinet.com/",
                ["computer-science"],
                ["cybersecurity"],
                level,
                "skill-badge",
                "free",
                "final-exam",
                "free",
                duration,
                notes="Free self-paced course with an online exam and a badge. Fortinet has described these certifications as lasting about two years. Higher NSE levels and Fortinet certified professional exams are a different, often paid, track.",
                sources=src + ["https://www.classcentral.com/report/free-developer-it-certifications/"],
                status="confirm",
            )
        )
    out.append(
        R(
            "Databricks Generative AI Fundamentals accreditation",
            "Databricks",
            "https://www.databricks.com/learn",
            ["artificial-intelligence"],
            ["generative-ai"],
            "beginner",
            "skill-badge",
            "free",
            "course-quiz",
            "free",
            "about 1 hour plus a 20-minute quiz",
            passing="80%",
            notes="Free, non-proctored quiz badge. Databricks associate and professional certification exams are paid.",
            sources=["https://howtoai.com/free-ai-certifications/"],
        )
    )
    out.append(
        R(
            "Databricks AI Agent Fundamentals",
            "Databricks",
            "https://www.databricks.com/learn",
            ["artificial-intelligence"],
            ["generative-ai"],
            "beginner",
            "skill-badge",
            "free",
            "course-quiz",
            "free",
            notes="Listed as a second free badge alongside Generative AI Fundamentals. Confirm it is still on the certification page.",
            sources=["https://howtoai.com/free-ai-certifications/"],
            status="confirm",
        )
    )
    out.append(
        R(
            "PortSwigger Web Security Academy",
            "PortSwigger",
            "https://portswigger.net/web-security",
            ["computer-science"],
            ["cybersecurity", "web-development"],
            "intermediate",
            "no-certificate",
            "free",
            "none",
            "none",
            notes="The academy labs are free and do not themselves award a completion certificate. The Burp Suite Certified Practitioner exam is a separate paid practical exam.",
            sources=["https://portswigger.net/web-security"],
            extra_labels=["free-training"],
        )
    )
    out.append(
        R(
            "Burp Suite Certified Practitioner",
            "PortSwigger",
            "https://portswigger.net/web-security/certification",
            ["computer-science"],
            ["cybersecurity"],
            "intermediate",
            "proctored-certification",
            "free-learning-paid-exam",
            "hands-on-lab",
            "paid",
            proctored=True,
            notes="Practical exam. Academy training is free. Confirm the current exam fee on PortSwigger.",
            sources=["https://portswigger.net/web-security/certification"],
            fee_note="paid; confirm on PortSwigger",
            extra_labels=["industry-certification", "free-training"],
            status="confirm",
        )
    )
    return out


def _anthropic_hf():
    src = ["https://howtoai.com/free-ai-certifications/", "https://www.classcentral.com/report/free-certificates/"]
    courses = [
        ("Claude 101", "1 hour 30 minutes", "beginner", ["generative-ai"]),
        ("AI Fluency: Framework and foundations", "4 hours", "beginner", ["artificial-intelligence"]),
        ("AI capabilities and limitations", "3 hours 30 minutes", "beginner", ["artificial-intelligence"]),
        ("AI Fluency for students", "3 hours", "beginner", ["artificial-intelligence"]),
        ("AI Fluency for educators", "1 hour 30 minutes", "beginner", ["artificial-intelligence"]),
        ("AI Fluency for builders", "3 hours", "intermediate", ["generative-ai", "software-engineering"]),
        ("Building with the Claude API", "", "intermediate", ["generative-ai", "software-engineering"]),
        ("Introduction to Model Context Protocol (Claude Academy)", "", "intermediate", ["generative-ai"]),
        ("Build an MCP server", "2 hours 30 minutes", "intermediate", ["software-engineering", "generative-ai"]),
        ("Introduction to evals", "1 hour", "intermediate", ["machine-learning", "generative-ai"]),
        ("Claude Code in action", "1 hour", "advanced", ["software-engineering", "generative-ai"]),
    ]
    out = []
    for name, duration, level, cats in courses:
        out.append(
            R(
                name,
                "Anthropic (Claude Academy)",
                "https://www.anthropic.com/learn",
                ["artificial-intelligence", "computer-science"],
                cats,
                level,
                "skill-badge",
                "free",
                "course-quiz",
                "free",
                duration,
                notes="Free completion badge with a free Claude account, as described by Class Central and independent checks in late 2026. Claude certification exams are paid and limited to partner-network members (about US$99–175).",
                sources=src,
                status="confirm",
            )
        )
    out.append(
        R(
            "Claude certification exams",
            "Anthropic",
            "https://www.anthropic.com/learn",
            ["artificial-intelligence"],
            ["generative-ai"],
            "intermediate",
            "proctored-certification",
            "free-learning-paid-exam",
            "proctored",
            "paid",
            proctored=True,
            fee_note="about US$99–175; partner network only",
            notes="Prep courses can be free. The exams are not open to the general public.",
            sources=["https://howtoai.com/free-ai-certifications/"],
            audience="partners",
            extra_labels=["restricted-audience", "industry-certification"],
        )
    )
    for name, url, notes in [
        ("Hugging Face AI Agents Course", "https://huggingface.co/learn/agents-course/unit0/introduction", "Two free levels: a fundamentals certificate for Unit 1, and a completion certificate that also needs a use-case and final challenge. Hugging Face describes certification as free."),
        ("Hugging Face MCP Course", "https://huggingface.co/learn/mcp-course/unit0/introduction", "Free certificate path, built with Anthropic. Requires experience in at least one programming language. Check the certification deadline on the course page."),
        ("Hugging Face Deep Reinforcement Learning", "https://huggingface.co/learn/deep-rl-course/unit0/introduction", "Free course. Confirm the certificate is still issued."),
        ("Hugging Face Audio Course", "https://huggingface.co/learn/audio-course/chapter0/introduction", "Free course. Confirm the certificate is still issued."),
    ]:
        out.append(
            R(
                name,
                "Hugging Face",
                url,
                ["artificial-intelligence", "computer-science"],
                ["generative-ai", "deep-learning"] if "Audio" in name or "Reinforcement" in name else ["generative-ai"],
                "intermediate",
                "certificate-of-completion",
                "free",
                "project",
                "free",
                "3–4 hours a week per unit for the agents course",
                notes=notes,
                sources=src,
                status="confirm" if "Confirm" in notes else "active",
            )
        )
    return out


def _paid_industry():
    """Major exams whose official study material is free or widely available at no cost."""
    out = []
    comptia = [
        ("CompTIA Tech+", ["computer-science-fundamentals"], "beginner", "US$129"),
        ("CompTIA A+ (two cores)", ["computer-science-fundamentals"], "beginner", "US$274 per core (US$548 for both)"),
        ("CompTIA Network+", ["computer-science-fundamentals"], "intermediate", "US$399"),
        ("CompTIA Security+", ["cybersecurity"], "intermediate", "US$439"),
        ("CompTIA Linux+", ["computer-science-fundamentals"], "intermediate", "US$399"),
        ("CompTIA Data+", ["data-analytics"], "intermediate", "US$264"),
        ("CompTIA DataSys+", ["databases"], "intermediate", "US$399"),
        ("CompTIA CySA+", ["cybersecurity"], "intermediate", "US$439"),
        ("CompTIA PenTest+", ["cybersecurity"], "intermediate", "US$439"),
        ("CompTIA SecurityX", ["cybersecurity"], "advanced", "US$544"),
        ("CompTIA SecAI+", ["cybersecurity", "artificial-intelligence"], "intermediate", "US$298"),
        ("CompTIA DataAI+", ["data-science", "artificial-intelligence"], "advanced", "US$544"),
    ]
    for name, cats, level, fee in comptia:
        domains = ["computer-science"]
        if "artificial-intelligence" in cats:
            domains.append("artificial-intelligence")
        out.append(
            R(
                name,
                "CompTIA",
                "https://www.comptia.org/certifications",
                domains,
                cats,
                level,
                "proctored-certification",
                "free-learning-paid-exam",
                "proctored",
                "paid",
                proctored=True,
                fee_note=fee + " US list, late 2026",
                notes="Official exam objectives are free. Vendor training bundles are paid. Professor Messer and similar community courses cover several of these at no cost, but they are not CompTIA-issued certificates. Student discounts exist in some countries.",
                sources=["https://getcertiy.com/guides/comptia-exam-costs-2026"],
                extra_labels=["industry-certification", "free-objectives"],
            )
        )
    isc2 = [
        ("ISC2 Certified in Cybersecurity (CC)", "beginner", "US$199"),
        ("ISC2 SSCP", "intermediate", "US$249"),
        ("ISC2 CCSP", "advanced", ["cybersecurity", "cloud-computing"], "US$599"),
        ("ISC2 CISSP", "advanced", ["cybersecurity"], "US$749"),
        ("ISC2 CSSLP", "advanced", ["cybersecurity", "software-engineering"], "US$599"),
    ]
    for row in isc2:
        if len(row) == 3:
            name, level, fee = row
            cats = ["cybersecurity"]
        else:
            name, level, cats, fee = row
        out.append(
            R(
                name,
                "ISC2",
                "https://www.isc2.org/register-for-exam/isc2-exam-pricing",
                ["computer-science"],
                cats,
                level,
                "proctored-certification",
                "free-learning-paid-exam",
                "proctored",
                "paid",
                proctored=True,
                fee_note=fee + " Americas list",
                notes="Self-study is possible from the public exam outline. Official training is paid. CC is no longer a universally free exam. CISSP also requires work experience for the full certification.",
                sources=["https://www.isc2.org/register-for-exam/isc2-exam-pricing"],
                extra_labels=["industry-certification"],
            )
        )
    py = [
        ("PCEP – Certified Entry-Level Python Programmer", "beginner", "from US$69", "40–50 minutes, 70% to pass on the 30-02 syllabus"),
        ("PCAP – Certified Associate in Python Programming", "intermediate", "paid; confirm on OpenEDG", ""),
        ("PCPP – Certified Professional in Python Programming", "advanced", "paid; confirm on OpenEDG", ""),
    ]
    for name, level, fee, passing in py:
        out.append(
            R(
                name,
                "Python Institute",
                "https://pythoninstitute.org/pcep-30-02",
                ["computer-science"],
                ["programming-languages"],
                level,
                "proctored-certification",
                "free-learning-paid-exam",
                "proctored",
                "paid",
                proctored=True,
                passing=passing,
                fee_note=fee,
                notes="Free Python courses exist all over this catalog (freeCodeCamp, Cisco Python Essentials, CS50P, Kaggle). The Python Institute exam voucher is paid and delivered through OpenEDG TestNow. PCEP-30-03 launched 31 October 2026; PCEP-30-02 stays active until 30 November 2027.",
                sources=["https://pythoninstitute.org/pcep-30-02"],
                extra_labels=["industry-certification", "free-training"],
            )
        )
    google_cloud = [
        ("Google Cloud Generative AI Leader", ["generative-ai", "cloud-computing"], ["artificial-intelligence"], "beginner", "US$99"),
        ("Google Cloud Digital Leader", ["cloud-computing"], ["computer-science"], "beginner", "US$99"),
        ("Associate Cloud Engineer", ["cloud-computing"], ["computer-science"], "intermediate", "US$125"),
        ("Professional Cloud Architect", ["cloud-computing"], ["computer-science"], "advanced", "US$200"),
        ("Professional Data Engineer", ["data-science", "cloud-computing"], ["computer-science"], "advanced", "US$200"),
        ("Professional Machine Learning Engineer", ["machine-learning", "cloud-computing"], ["artificial-intelligence"], "advanced", "US$200"),
        ("Professional Cloud Security Engineer", ["cybersecurity", "cloud-computing"], ["computer-science"], "advanced", "US$200"),
    ]
    for name, cats, domains, level, fee in google_cloud:
        out.append(
            R(
                name,
                "Google Cloud",
                "https://cloud.google.com/learn/certification",
                domains,
                cats,
                level,
                "proctored-certification",
                "free-learning-paid-exam",
                "proctored",
                "paid",
                proctored=True,
                fee_note=fee + " cited in 2026 roundups; confirm",
                notes="Learning paths and many skill badges on Google Skills are free within the monthly lab-credit allotment. The certification exam is paid. Partner and customer cohort programs sometimes supply vouchers.",
                sources=["https://getyourcert.org/guides/free-cloud-certifications", "https://howtoai.com/free-ai-certifications/"],
                extra_labels=["industry-certification", "free-training", "student-voucher"],
            )
        )
    others = [
        ("NVIDIA-Certified Associate: Generative AI LLMs (NCA-GENL)", "NVIDIA", "https://www.nvidia.com/en-us/learn/certification/", ["generative-ai"], ["artificial-intelligence"], "intermediate", "US$125"),
        ("NVIDIA-Certified Associate: AI Infrastructure and Operations (NCA-AIIO)", "NVIDIA", "https://www.nvidia.com/en-us/learn/certification/", ["cloud-computing", "machine-learning"], ["artificial-intelligence", "computer-science"], "intermediate", "US$125"),
        ("Cisco Certified Support Technician (CCST) Cybersecurity", "Cisco", "https://www.netacad.com/", ["cybersecurity"], ["computer-science"], "beginner", "paid; confirm"),
        ("Cisco Certified Support Technician (CCST) Networking", "Cisco", "https://www.netacad.com/", ["computer-science-fundamentals"], ["computer-science"], "beginner", "paid; confirm"),
        ("Cisco CCNA", "Cisco", "https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html", ["computer-science-fundamentals"], ["computer-science"], "intermediate", "paid; confirm"),
        ("Linux Foundation CKA (Certified Kubernetes Administrator)", "CNCF and Linux Foundation", "https://www.cncf.io/training/certification/", ["devops", "cloud-computing"], ["computer-science"], "intermediate", "paid; confirm"),
        ("Linux Foundation CKAD (Certified Kubernetes Application Developer)", "CNCF and Linux Foundation", "https://www.cncf.io/training/certification/", ["devops"], ["computer-science"], "intermediate", "paid; confirm"),
        ("Linux Foundation CKS (Certified Kubernetes Security Specialist)", "CNCF and Linux Foundation", "https://www.cncf.io/training/certification/", ["devops", "cybersecurity"], ["computer-science"], "advanced", "paid; confirm"),
        ("TensorFlow Developer Certificate", "Google and TensorFlow", "https://www.tensorflow.org/certificate", ["deep-learning"], ["artificial-intelligence"], "intermediate", "paid; confirm"),
        ("GitHub Foundations (duplicate see Microsoft list if both present)", "GitHub", "https://examregistration.github.com/", ["devops"], ["computer-science"], "beginner", "paid"),
    ]
    # skip the duplicate github one - I included a note by mistake. Filter it.
    for name, provider, url, cats, domains, level, fee in others:
        if name.startswith("GitHub Foundations"):
            continue
        out.append(
            R(
                name,
                provider,
                url,
                domains,
                cats,
                level,
                "proctored-certification",
                "free-learning-paid-exam",
                "proctored" if "Kubernetes" in name or "CCNA" in name or "CCST" in name or "NVIDIA" in name or "TensorFlow" in name else "proctored",
                "paid",
                proctored=True,
                fee_note=fee,
                notes="Official objectives or free introductory courses exist (NVIDIA DLI free courses, Cisco Networking Academy, Kubernetes docs). The exam fee is not free. Kubernetes exams are hands-on and proctored.",
                sources=["https://howtoai.com/free-ai-certifications/"],
                extra_labels=["industry-certification", "free-training"],
            )
        )
    return out


def _paid_content():
    """Well-known programs where the videos are free and the certificate is not."""
    src = ["https://howtoai.com/free-ai-certifications/", "https://info.deeplearning.ai/knowledge-base/draft-understanding-certificates-and-accomplishments-in-deeplearning.ai-courses"]
    rows = [
        ("DeepLearning.AI short courses (prompting, agents, RAG, and similar)", "DeepLearning.AI", "https://www.deeplearning.ai/courses/", ["generative-ai"], ["artificial-intelligence"], "Videos are free. Quizzes, labs, and accomplishments require a Pro membership (about US$25/month billed yearly or US$30 monthly in late 2026)."),
        ("Deep Learning Specialization", "DeepLearning.AI on Coursera", "https://www.coursera.org/specializations/deep-learning", ["deep-learning"], ["artificial-intelligence"], "Audit of many Coursera lectures can be free. The certificate requires payment."),
        ("Machine Learning Specialization", "DeepLearning.AI and Stanford on Coursera", "https://www.coursera.org/specializations/machine-learning-introduction", ["machine-learning"], ["artificial-intelligence", "mathematics"], "Andrew Ng's machine learning program. Certificate is paid. Audit availability changes by course."),
        ("Mathematics for Machine Learning", "Imperial College London on Coursera", "https://www.coursera.org/specializations/mathematics-machine-learning", ["linear-algebra", "statistics-probability", "mathematics"], ["mathematics", "artificial-intelligence"], "Linear algebra, multivariate calculus, and PCA. Certificate is paid."),
        ("Google Data Analytics Professional Certificate", "Google on Coursera", "https://www.coursera.org/professional-certificates/google-data-analytics", ["data-analytics"], ["computer-science"], "Career certificate via Coursera subscription, not a free badge."),
        ("Google Cybersecurity Professional Certificate", "Google on Coursera", "https://www.coursera.org/professional-certificates/google-cybersecurity", ["cybersecurity"], ["computer-science"], "Paid Coursera professional certificate. Distinct from free Google Skills badges."),
        ("Google IT Support Professional Certificate", "Google on Coursera", "https://www.coursera.org/professional-certificates/google-it-support", ["computer-science-fundamentals"], ["computer-science"], "Paid Coursera professional certificate."),
        ("IBM Data Science Professional Certificate", "IBM on Coursera", "https://www.coursera.org/professional-certificates/ibm-data-science", ["data-science"], ["computer-science", "artificial-intelligence"], "Paid Coursera program. IBM Cognitive Class and SkillsBuild are the free IBM routes."),
        ("Google AI Essentials", "Google on Coursera", "https://grow.google/ai-essentials/", ["generative-ai"], ["artificial-intelligence"], "Late 2026 reports: about US$49/month on Coursera after a short trial in the US and Canada."),
        ("MITx introductory probability, statistics, and computation courses", "MITx on edX", "https://www.edx.org/school/mitx", ["statistics-probability", "computer-science-fundamentals", "mathematics"], ["mathematics", "computer-science"], "Audit is often free. A verified certificate is paid. MIT OpenCourseWare itself does not issue a certificate."),
    ]
    out = []
    for name, provider, url, cats, domains, notes in rows:
        out.append(
            R(
                name,
                provider,
                url,
                domains,
                cats,
                "intermediate",
                "certificate-of-completion",
                "free-content-paid-certificate",
                "course-quiz",
                "paid",
                notes=notes,
                sources=src,
                extra_labels=["paid-certificate", "free-content"],
                fee_note="certificate or subscription required",
            )
        )
    return out


def _other_free():
    src = ["https://www.classcentral.com/report/free-developer-it-certifications/"]
    out = []
    code_signal = [
        ("Introduction to Programming with Python", ["programming-languages"], "beginner"),
        ("JavaScript Programming for Beginners", ["programming-languages", "web-development"], "beginner"),
        ("Java Programming for Beginners", ["programming-languages"], "beginner"),
        ("Implementing AI Algorithms from Scratch", ["machine-learning", "algorithms-data-structures"], "intermediate"),
        ("Introduction to Machine Learning with scikit-learn", ["machine-learning"], "intermediate"),
        ("Prompt Engineering for Everyone", ["generative-ai"], "beginner"),
        ("Four-Week Coding Interview Prep in Python", ["algorithms-data-structures"], "intermediate"),
    ]
    for name, cats, level in code_signal:
        domains = ["computer-science"]
        if "machine-learning" in cats or "generative-ai" in cats:
            domains.append("artificial-intelligence")
        out.append(
            R(
                f"CodeSignal Learn: {name}",
                "CodeSignal",
                "https://codesignal.com/learn",
                domains,
                cats,
                level,
                "certificate-of-completion",
                "free",
                "course-quiz",
                "free",
                notes="CodeSignal Learn has offered free certificates across a very large catalog (Class Central cited 2000+ courses). Paths and free tiers change; confirm the certificate toggle on the course.",
                sources=src,
                status="confirm",
            )
        )
    simplilearn = [
        ("Introduction to Data Science", ["data-science"]),
        ("Generative AI for Beginners", ["generative-ai"]),
        ("Get Started with Databricks for Machine Learning", ["machine-learning"]),
        ("Introduction to C++", ["programming-languages"]),
    ]
    for name, cats in simplilearn:
        domains = ["artificial-intelligence"] if cats[0] != "programming-languages" and cats[0] != "data-science" else ["computer-science"]
        if cats[0] in ("machine-learning", "generative-ai"):
            domains = ["artificial-intelligence", "computer-science"]
        out.append(
            R(
                f"Simplilearn SkillUp: {name}",
                "Simplilearn",
                "https://www.simplilearn.com/skillup-free-online-courses",
                domains,
                cats,
                "beginner",
                "certificate-of-completion",
                "free",
                "course-quiz",
                "free",
                notes="SkillUp free courses have included a certificate. Simplilearn's paid bootcamps are separate. Confirm the course is still in the free catalog.",
                sources=src,
                status="confirm",
            )
        )
    upgrad = [
        ("Programming with Python: Introduction for Beginners", ["programming-languages"]),
        ("Introduction to Natural Language Processing", ["generative-ai"]),
        ("Introduction to Database Design with MySQL", ["databases"]),
        ("Core Java Basics", ["programming-languages"]),
        ("Introduction to Blockchain Technology", ["computer-science-fundamentals"]),
    ]
    for name, cats in upgrad:
        domains = ["computer-science"]
        if "generative-ai" in cats:
            domains.append("artificial-intelligence")
        out.append(
            R(
                f"upGrad: {name}",
                "upGrad",
                "https://www.upgrad.com/free-courses/",
                domains,
                cats,
                "beginner",
                "certificate-of-completion",
                "free",
                "course-quiz",
                "free",
                notes="upGrad has issued a free e-certificate after free modules. Registration may ask for a phone number and can lead to marketing contact. Confirm before enrolling.",
                sources=src,
                status="confirm",
            )
        )
    out.append(
        R(
            "Digital Skills: Artificial Intelligence",
            "Accenture via FutureLearn",
            "https://www.futurelearn.com/",
            ["artificial-intelligence"],
            ["artificial-intelligence"],
            "beginner",
            "certificate-of-completion",
            "free",
            "course-quiz",
            "free",
            notes="FutureLearn 'digital upgrade' courses have included a free Certificate of Achievement. Many other FutureLearn certificates are paid. Confirm this run still has a free upgrade.",
            sources=["https://www.classcentral.com/report/free-certificates/"],
            status="confirm",
        )
    )
    out.append(
        R(
            "Introduction to Bayesian Data Analysis",
            "Hasso Plattner Institute (openHPI)",
            "https://open.hpi.de/",
            ["mathematics", "artificial-intelligence"],
            ["statistics-probability"],
            "intermediate",
            "certificate-of-completion",
            "free",
            "final-exam",
            "free",
            notes="openHPI issues free certificates of participation and, with a higher score, certificates of achievement. This course was listed in English.",
            sources=src,
            status="confirm",
            extra_labels=["academic"],
        )
    )
    out.append(
        R(
            "Understanding Embeddings for Natural Language Processing",
            "Hasso Plattner Institute (openHPI)",
            "https://open.hpi.de/",
            ["artificial-intelligence"],
            ["generative-ai", "deep-learning"],
            "intermediate",
            "certificate-of-completion",
            "free",
            "final-exam",
            "free",
            notes="Free openHPI certificate when the course is offered. Many openHPI courses are in German.",
            sources=src,
            status="confirm",
        )
    )
    out.append(
        R(
            "Introduction to Quantum Computing with Qiskit",
            "Hasso Plattner Institute and IBM Quantum",
            "https://open.hpi.de/",
            ["computer-science", "mathematics"],
            ["quantum-computing"],
            "intermediate",
            "certificate-of-completion",
            "free",
            "final-exam",
            "free",
            notes="Listed by Class Central as an English openHPI course with a free certificate. Confirm the current run.",
            sources=src,
            status="confirm",
        )
    )
    out.append(
        R(
            "Data Science Bootcamp",
            "Hasso Plattner Institute (openHPI)",
            "https://open.hpi.de/",
            ["computer-science"],
            ["data-science"],
            "beginner",
            "certificate-of-completion",
            "free",
            "final-exam",
            "free",
            sources=src,
            status="confirm",
            notes="Free openHPI records of participation or achievement, depending on score.",
        )
    )
    out.append(
        R(
            "Salesforce Trailhead badges (Agentforce and platform trails)",
            "Salesforce",
            "https://trailhead.salesforce.com/",
            ["computer-science", "artificial-intelligence"],
            ["generative-ai", "software-engineering"],
            "beginner",
            "skill-badge",
            "free",
            "hands-on-lab",
            "free",
            notes="Trailhead badges and superbadges are free. Agentblazer status renews yearly. The Agentforce Specialist certification exam has been a paid exam (about US$200 in late 2026 roundups).",
            sources=["https://howtoai.com/free-ai-certifications/"],
            extra_labels=["free-training"],
        )
    )
    out.append(
        R(
            "LinkedIn Learning technology courses with a free certificate",
            "LinkedIn Learning",
            "https://www.linkedin.com/learning/",
            ["computer-science"],
            ["programming-languages", "data-science", "cybersecurity"],
            "beginner",
            "certificate-of-completion",
            "subscription",
            "course-quiz",
            "free",
            notes="Class Central identified a subset of LinkedIn Learning courses and paths whose certificate does not need an extra fee. LinkedIn Learning itself is usually a paid or trial subscription, so treat access as conditional. Examples cited in 2026 include programming foundations, data-analytics foundations, and career essentials in generative AI.",
            sources=["https://www.classcentral.com/report/free-certificates/"],
            status="confirm",
            extra_labels=["subscription"],
        )
    )
    return out
