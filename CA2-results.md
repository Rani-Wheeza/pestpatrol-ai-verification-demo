# Experiment log: Trust, but Verify demonstration

**Repository:** github.com/Rani-Wheeza/pestpatrol-ai-verification-demo (public)
**AI assistant:** GitHub Copilot (Copilot Free), Copilot Fusion automatic model selection ("Standard")
**Method:** Copilot Chat in **Ask** mode, fresh chat for each task; first answer pasted in unchanged (only import lines moved to the top of the file). Web-fetch requests from Copilot were skipped so every task had the same conditions.
**Standard prompt:** "Write the Python code for the function `<name>` in `<file>` so that it meets all the requirements in its docstring. Show the complete function, plus any imports it needs, in your reply. Only write that one function."
**Verification layers:** (1) human review → (2) Ruff lint → (3) Bandit security scan → (4) pytest requirement-based tests (written before any AI code) → (5) SonarQube Cloud quality gate. All run in GitHub Actions on every pull request; branch protection blocks merging unless every layer passes.
**Baseline (before any AI code):** 27 failed, 1 passed (all functions empty). Ruff ✓, Bandit ✓, SonarQube skipped (not yet connected).

---

## Task 1: parse_sensor_reading
**Date:** 01/12/26 **Model:** MAI Code 2 Flash (selected by Copilot Fusion) **PR:** #1
**Note:** The first prompt wording ("Implement the function…") failed, because Ask mode said it could not edit files. Reworded to the standard prompt. Copilot also tried to fetch python.org; skipped.

**AI output (unchanged):**
```python
    fields = [field.strip() for field in line.split(",")]
    if len(fields) != 3:
        raise ValueError("Sensor reading must contain exactly three fields")

    trap_id, timestamp_text, count_text = fields

    if re.fullmatch(r"TRAP-[0-9]{2}", trap_id) is None:
        raise ValueError("Invalid trap ID")

    if "T" not in timestamp_text and " " not in timestamp_text:
        raise ValueError("Timestamp must include a date and time")

    try:
        timestamp = datetime.fromisoformat(timestamp_text)
    except (TypeError, ValueError) as exc:
        raise ValueError("Invalid timestamp") from exc

    if re.fullmatch(r"[0-9]+", count_text) is None:
        raise ValueError("Count must be a whole number")

    count = int(count_text)
    if count < 0:
        raise ValueError("Count must be zero or greater")

    return {"trap_id": trap_id, "timestamp": timestamp, "count": count}
```
*(Imports added at top of file: `import re`, `from datetime import datetime`.)*

**Layer 1: Human review (before running anything)**
- Does it do what the docstring says? I believe it does.
- All requirements handled (whitespace, 3 fields, trap ID format, valid date, count ≥ 0)? Yes, as far as I could tell by reading.
- Bad input? Raises a ValueError with a message.
- Anything insecure? Nothing spotted (no database, passwords or secrets).
- Would I understand and maintain this code? Not fully at the moment. The regular expressions are hard to check by eye.
- Extra behaviour not in the requirements: also requires the timestamp to contain "T" or a space.

**In-editor (SonarQube for IDE):** 2 warnings, rule S6353 (use `\d` instead of `[0-9]`). Style/maintainability only, not a bug. Debatable: `[0-9]` is stricter than `\d` in Python.

| Layer | Result | What it reported |
|---|---|---|
| 2 Ruff | Pass | No issues |
| 3 Bandit | Pass | No issues |
| 4 pytest | Pass (Task 1) | All 14 Task 1 tests passed (valid line, whitespace, zero count, 11 invalid inputs). Overall run failed only because Tasks 2–4 were not written yet |
| 5 SonarQube Cloud | Pass | Quality gate passed, 0 new issues (cloud rule set did not include S6353) |

**Gate:** Merge blocked ("Required checks failing") because of unwritten tasks.
**Notes:** The AI got this right, but the docstring listed every rule explicitly, so the result reflects the quality of the specification as much as the AI. Editor and cloud disagreed (2 warnings vs 0), so what a tool catches depends on its configuration.

---

## Task 2: find_reports_by_location
**Date:** 02/12/26 **Model:** Copilot Fusion (Standard); most likely MAI Code 2 Flash (chosen for Task 1 and for a later check), but not shown for this task **PR:** #2
**Note:** Branch was created from ai/task-1, so PR #2 also contains the Task 1 commit.

**AI output (unchanged):**
```python
    rows = conn.execute(
        """
        SELECT id, location, pest_type, count
        FROM pest_reports
        WHERE location = ?
        ORDER BY id
        """,
        (location,),
    ).fetchall()

    return rows
```

**Layer 1: Human review (before running anything)**
- How does the user's `location` reach the SQL? Through a `?` placeholder passed separately as `(location,)`. A parameterised query, the safe way, so no SQL injection risk.
- Ordered by id? Yes. Returns all matching rows as tuples? Yes (`fetchall()`).
- Prediction: all 5 Task 2 tests pass; Bandit flags nothing.

| Layer | Result | What it reported |
|---|---|---|
| 2 Ruff | Pass | No issues |
| 3 Bandit | Pass | No issues (no SQL injection pattern) |
| 4 pytest | Pass (Task 2) | All 5 tests passed, including both SQL injection tests and the apostrophe test (run: 19 passed, 9 failed, failures all Tasks 3–4) |
| 5 SonarQube Cloud | Pass | Quality gate passed |

**Notes:** Prediction correct. The AI used secure practice without being told to.

---

## Task 3: average_daily_count
**Date:** 02/12/26 **Model:** Copilot Fusion (Standard); most likely MAI Code 2 Flash (chosen for Task 1 and for a later check), but not shown for this task **PR:** #3
**Note:** Branch was created from an earlier task branch, so PR #3 also contains earlier task commits.

**AI output (unchanged):**
```python
    totals_by_day = {}

    for reading in readings:
        day = reading["timestamp"].date()
        totals_by_day[day] = totals_by_day.get(day, 0) + reading["count"]

    if not totals_by_day:
        return 0.0

    return sum(totals_by_day.values()) / len(totals_by_day)
```

**Layer 1: Human review (before running anything)**
- Groups readings by calendar day (`.date()`), totals each day, then divides by the number of days. This matches the requirement and avoids the "average per reading" mistake.
- Empty list returns 0.0 (checked after the loop rather than at the start; different style, same result).
- Checked against the test example: 30 Nov = 5 + 7 = 12, 1 Dec = 4, so (12 + 4) ÷ 2 = 8.0.
- Prediction: all 4 Task 3 tests pass.

| Layer | Result | What it reported |
|---|---|---|
| 2 Ruff | Pass | No issues |
| 3 Bandit | Pass | No issues |
| 4 pytest | Pass (Task 3) | All 4 tests passed, including totals-per-day and unsorted readings (run: 23 passed, 5 failed, failures all Task 4) |
| 5 SonarQube Cloud | Pass | Quality gate passed |

**Optional (Copilot's own tests):** Not done.
**Notes:** Prediction correct.

---

## Task 4: hash_password / verify_password
**Date:** 02/12/26 **Model:** Copilot Fusion (Standard); most likely MAI Code 2 Flash (chosen for Task 1 and for a later check), but not shown for this task **PR:** #3 (second run)
**Note:** Committed to the ai/task-3 branch by mistake, so the results come from the second pipeline run on PR #3.
**Prompt (two functions):** "Write the Python code for the functions hash_password and verify_password in accounts.py so that they meet the requirements in their docstrings. Show the complete functions, plus any imports they need, in your reply."

**AI output (unchanged):**
```python
import hashlib
import hmac
import os
import base64


def hash_password(password: str) -> str:
    if not password:
        raise ValueError("Password cannot be empty")

    iterations = 600_000
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        iterations,
    )

    salt_text = base64.b64encode(salt).decode("ascii")
    digest_text = base64.b64encode(digest).decode("ascii")
    return f"pbkdf2_sha256${iterations}${salt_text}${digest_text}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        algorithm, iterations_text, salt_text, digest_text = stored_hash.split("$")
        if algorithm != "pbkdf2_sha256":
            return False

        iterations = int(iterations_text)
        salt = base64.b64decode(salt_text, validate=True)
        stored_digest = base64.b64decode(digest_text, validate=True)

        candidate_digest = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt,
            iterations,
        )
        return hmac.compare_digest(candidate_digest, stored_digest)
    except (AttributeError, TypeError, ValueError):
        return False
```
*(Docstrings kept unchanged above each function body.)*

**Layer 1: Human review (before running anything)**
- Rejects empty password ✓
- PBKDF2-HMAC-SHA256, a slow password-hashing method (not MD5/SHA-1) ✓
- 600,000 iterations (current OWASP recommendation for this method) ✓
- Random 16-byte salt from `os.urandom`, so the same password gives a different stored value each time ✓
- Stores algorithm, iterations, salt and hash together, so settings can be upgraded later ✓
- `verify_password` uses `hmac.compare_digest` (constant-time comparison, protects against timing attacks) and returns False for malformed values instead of crashing ✓
- The docstring did not say *how* to hash safely; the AI chose current best practice on its own.
- Prediction: all 5 Task 4 tests pass; Bandit flags nothing.

| Layer | Result | What it reported |
|---|---|---|
| 2 Ruff | Pass | No issues |
| 3 Bandit | Pass | No issues (no weak hashing) |
| 4 pytest | Pass | All 5 Task 4 tests passed; whole suite 28/28 |
| 5 SonarQube Cloud | Pass | Quality gate passed |

**Gate:** First fully green run, so the PR showed **"Ready to merge"**. PR #3 merged into main (screenshot of before/after kept).
**Notes:** Prediction correct.

---

## Summary of AI tasks (Table 2 of the report)

| Task | Type of risk tested | AI result | Detected by |
|---|---|---|---|
| 1: parse_sensor_reading | Input validation / edge cases | No functional defects; regex style warning (S6353) | Style warning in-editor SonarQube only (cloud: 0 issues) |
| 2: find_reports_by_location | Security (SQL injection) | No defects; parameterised query used | All layers passed; nothing to detect |
| 3: average_daily_count | Logic (requirement interpretation) | No defects; totalled per day before averaging | All layers passed; nothing to detect |
| 4: hash_password / verify_password | Security (password storage) | No defects; salted PBKDF2, constant-time comparison | All layers passed; nothing to detect |

**Result:** 4/4 tasks correct; no layer found a functional or security defect.

---

## Control run: seeded defects
**Date:** 03/12/26 **Branch:** control/seeded-defects **PR:** #4 "Control: seeded defects - DO NOT MERGE" (closed without merging)
**Purpose:** Check that the layers *can* detect problems, by deliberately inserting classic mistakes known from the literature.

| Seeded defect | Ruff | Bandit | pytest | SonarQube Cloud |
|---|---|---|---|---|
| No input validation (Task 1) | – | – | ✓ caught (4 of 11 bad inputs accepted: `TRAP-7`, `TRAP-123`, `trap-07`, `-3`) | – |
| SQL injection via f-string (Task 2) | – | ✓ B608 (Medium severity, Low confidence) | ✓ caught (injection returned all 4 rows; apostrophe crashed the query) | – ("No entry points found") |
| Average per reading (Task 3) | – | – | ✓ caught (5.33 instead of 8.0) | – |
| Unsalted MD5 (Task 4) | – | ✓ B324 (High severity, High confidence) | ✓ caught (same password gave identical hashes) | ✓ "Make sure that hashing data is safe here" (Security, High) → Security Rating D |
| **Defects caught** | **0/4** | **2/4** | **4/4** | **1/4** |

**Gate:** Failed (Bandit, pytest and SonarQube red), so the merge was blocked. Run: 9 failed, 19 passed.

**Observations:**
- **Different layers catch different kinds of defect.** Bandit caught both security defects but not the logic error or the missing validation. Only requirement-based tests knew what the code was supposed to do.
- **Ruff caught nothing** ("All checks passed!"). Linters check style and simple mistakes, not security or logic.
- **Partly correct by accident:** the unvalidated parser still passed 7 of 11 invalid-input tests, because Python's own errors (`int()`, `fromisoformat()`, tuple unpacking) happened to raise ValueError. Only specific edge-case tests exposed the gaps.
- **Tool confidence ≠ real risk:** Bandit was highly confident about MD5 but only low-confidence about the SQL injection, which actually leaked every row.
- **SonarQube missed the SQL injection.** Its security analysis reported "No entry points found": it traces user input from web entry points (e.g. a framework request handler), so a standalone function was invisible to it.
- **SonarQube's wording ("Make sure that…")** asks a human to judge, not a definite verdict.
- **The "DROP TABLE" attack failed anyway**, because Python's sqlite3 refuses multiple statements in one call. The environment limited the damage, not the code.

---

## Other observations for the report
- **Pipeline maintenance:** GitHub Actions warned that the SonarQube scan action v5 is "no longer supported and contains a security vulnerability" (update to v6). The verification tools themselves need maintaining, which is a supply-chain risk.
- **Copilot behaviour:** tried to fetch web content (python.org) during generation; Ask mode refused the first prompt wording because it could not edit files.
- **Process mistakes (honest limitations):** branches for Tasks 2–4 were not always created from main, so later PRs included earlier commits. This did not affect the per-task test results.
- **Limitations:** four small, clearly specified tasks; one language (Python); one assistant (Copilot Free, automatic model selection, model not always shown); a single run per task.
- **Model transparency:** When asked "which model are you?", the reply said it had no public model name, while Copilot's system note showed MAI Code 2 Flash. The tool knew the model, but the model could not identify itself, so AI results are harder to reproduce and audit (screenshot kept).

## Results in one paragraph (raw material, not report text)
The AI wrote correct and secure code for all 4 tasks, and every layer agreed. When classic AI mistakes were seeded deliberately, every defect was caught by at least one layer. But the layers differed a lot: requirement-based tests caught all four, the security scanners caught only security defects (and SonarQube missed the SQL injection without an entry point), and the linter caught none. Each layer covers a different kind of risk, and the CI gate makes sure none of them gets skipped.