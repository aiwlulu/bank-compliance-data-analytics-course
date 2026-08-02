# Bank Compliance Data Analytics Course Design

## Product direction

`bank-compliance-data-analytics-course` is a free, self-paced Traditional Chinese course for bank compliance and audit professionals in Taiwan who want to use data more effectively without becoming software engineers. Taiwan regulations and regulator guidance form the local context; FATF, Basel Committee and Wolfsberg materials provide the international frame. The course is educational and does not provide legal advice.

The learning model is case-first and portfolio-oriented. Learners begin with a compliance decision, identify the evidence needed, inspect a synthetic dataset, perform the smallest useful amount of Excel, SQL, Python or Power BI work, and explain the result to a reviewer or compliance manager. Technical syntax stays concise because AI can help produce it; the durable skills are risk reasoning, data-quality judgment, alert investigation, control design, validation and communication.

## Curriculum and deliverables

Ten chapters cover learning method and AI collaboration; Taiwan and international compliance frameworks; privacy, governance and analytical ethics; Excel data-quality checks; SQL monitoring queries; KYC/CDD/EDD and customer risk rating; AML transaction monitoring and alert triage; sanctions, PEP and adverse-media screening; Power BI management reporting; and model-risk validation with a capstone.

Four portfolio projects anchor the course:

1. KYC customer-risk segmentation and review queue.
2. AML transaction-monitoring scenario with false-positive analysis.
3. Sanctions-name fuzzy matching and human-review design.
4. Compliance management dashboard plus an end-to-end case-study report.

Each project includes a synthetic dataset, starter assets, an AI prompt, acceptance criteria, a reference output description and a communication section. Every case study must state its risk hypothesis, data limitations, false-positive and false-negative implications, investigation workflow, governance controls and next validation step.

## Repository architecture

The existing topic-agnostic static course engine is reused under `src/`, while all identity and curriculum material is rebuilt. Product configuration, taxonomy and chapter data live under `course/`. `datasets/` contains synthetic data only. `labs/` contains short, reproducible exercises and starter queries or notebooks. `portfolio/` contains reusable case-study templates and rubrics. Official-source citations carry an access or effective date so time-sensitive regulatory statements can be reviewed.

Automated checks protect course identity, chapter and unit counts, required portfolio fields, synthetic-data declarations, source quality and site buildability. The repository must build as a static site, require no learner account and keep progress only in local browser storage.

