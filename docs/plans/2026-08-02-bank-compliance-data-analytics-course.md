# Bank Compliance Data Analytics Course Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Build an independent, verified Traditional Chinese bank-compliance data-analytics course with concise technical instruction and portfolio-ready case studies.

**Architecture:** Reuse the reference repository's topic-agnostic static course engine while replacing all product-specific configuration and content. Add dedicated synthetic datasets, labs and portfolio templates, with tests enforcing course identity, content structure and responsible-use boundaries.

**Tech Stack:** Python 3.11+, JSON, CSV, SQL, Jupyter-compatible Python, vanilla HTML/CSS/JavaScript, Node test runner, `unittest`, uv.

### Task 1: Lock product identity and curriculum contract

**Files:**
- Create: `tests/test_course_identity.py`
- Create: `tests/test_portfolio_contract.py`
- Create: `PRODUCT.md`
- Create: `course/course.config.json`

**Steps:**
1. Write failing tests for the project slug, ten chapters, required learning outcomes, four portfolio projects and educational-use disclaimer.
2. Run the focused tests and confirm the missing files fail for the expected reason.
3. Add the minimum product and course configuration needed to pass.
4. Re-run the focused tests.

### Task 2: Reuse and generalize the static course engine

**Files:**
- Create: `src/build/*`, `src/web/*`, `Makefile`, `pyproject.toml`, `uv.lock`
- Create: `tests/test_course_engine.py`

**Steps:**
1. Write a failing test proving the engine can load the new course configuration without backend-course identity leakage.
2. Copy the topic-agnostic engine and existing engine tests from the reference repository.
3. Remove any remaining subject-specific labels and make the focused test pass.
4. Run the full inherited engine test suite.

### Task 3: Build the ten-chapter course corpus

**Files:**
- Create: `course/data/ch0.json` through `course/data/ch9.json`
- Create: `course/taxonomy/concepts.py`
- Create: `course/taxonomy/patterns.py`
- Create: `course/data/oe-tech.json`

**Steps:**
1. Extend the content-contract test to require every unit to contain a decision-focused assessment and source metadata.
2. Verify the test fails because chapter data is absent.
3. Write concise case-first chapter content with official-source citations.
4. Run identity, schema and audit tests until green.

### Task 4: Add portfolio projects and synthetic datasets

**Files:**
- Create: `portfolio/README.md`
- Create: `portfolio/case-study-template.md`
- Create: `portfolio/*/brief.md`
- Create: `datasets/*.csv`
- Create: `datasets/DATA_DICTIONARY.md`
- Create: `labs/*.sql`, `labs/*.py`, `labs/*.md`

**Steps:**
1. Write failing tests for dataset declarations, expected columns, non-production disclaimers and portfolio rubric sections.
2. Run them and confirm the absent artifacts cause the failures.
3. Add compact synthetic datasets, starter analyses, AI prompts and four briefs.
4. Re-run the tests and execute SQL/Python examples against the datasets.

### Task 5: Finish documentation, presentation and verification

**Files:**
- Create: `README.md`, `DESIGN.md`, `DESIGN.json`, `LICENSE`, `.env.example`
- Create: `course/assets/og.png`

**Steps:**
1. Add a failing repository check for old subject identity, missing disclaimers and invalid internal links.
2. Write the learner guide, curriculum map, source policy, portfolio instructions and visual identity.
3. Generate the social preview and build the static site.
4. Run Python tests, Node tests, `make check`, `make build` and link/reference verification.
5. Initialize the `main` branch, create focused commits and publish the independent GitHub repository if authenticated access is available.

