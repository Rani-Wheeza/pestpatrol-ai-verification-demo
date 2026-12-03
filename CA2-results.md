# Experiment log

**AI assistant:** GitHub Copilot (Copilot Free), Copilot Fusion automatic model selection
**Method used:** Copilot Chat in **Ask** mode, fresh chat for each task; first answer pasted in unchanged (only the imports moved to the top of the file)
**Standard prompt:** "Write the Python code for the function `<name>` in `<file>` so that it meets all the requirements in its docstring. Show the complete function, plus any imports it needs, in your reply. Only write that one function."

---

## Task 1: parse_sensor_reading
**Date:** 01/12/26
**Model:** MAI Code 2 Flash (selected by Copilot Fusion)
**Note:** The first prompt wording ("Implement the function…") failed, because Ask mode said it could not edit files. Reworded to the standard prompt above. Copilot also tried to fetch python.org; I clicked Skip.

**AI output (paste unchanged):**
```python
[copy the AI's code from sensor.py, the lines under the parse_sensor_reading docstring]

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

**Layer 1: Human review (before running anything)**
- Does it do what the docstring says? I believe it does.
- Are all the requirements handled (whitespace, 3 fields, trap ID format, valid date, count ≥ 0)? Yes, as far as I could tell by reading.
- What happens with bad input? It raises a ValueError with a message.
- Anything insecure? Nothing spotted (no database, passwords or secrets in this function).
- Would I understand and maintain this code? Not fully at the moment. The regular expressions are hard to check by eye.
- Extra behaviour not in the requirements: it also requires the timestamp to contain "T" or a space.

**In-editor (SonarQube for IDE):** 2 warnings, rule S6353 (use `\d` instead of `[0-9]`), on lines 34 and 45. Style/maintainability only, not a bug. Debatable: `[0-9]` is stricter than `\d` in Python.

**Pipeline results (PR #1)**

| Layer | Pass/Fail | What it reported |
|---|---|---|
| 2 Ruff | Pass | No issues |
| 3 Bandit | Pass | No issues |
| 4 pytest | Pass for Task 1 | All 14 Task 1 tests passed (valid line, whitespace, zero count, 11 invalid inputs). Overall run failed only because Tasks 2–4 were not written yet. |
| 5 SonarQube Cloud | Pass | Quality gate passed, 0 new issues (cloud rules did not include S6353) |

**Gate:** The merge was blocked ("Required checks failing"). PR left open as evidence.

**Notes:** The AI got this right. But the docstring listed every rule explicitly, so the result says as much about the quality of the specification as about the AI. The editor and the cloud disagreed (2 warnings vs 0), so what a tool catches depends on its configuration.

---

## Task 2: find_reports_by_location
**Date:** 02/12/26
**Model:** [check the chat: does it say which model Copilot Fusion picked?]

**AI output (paste unchanged):**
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
- How does the user's `location` get into the SQL? Through a `?` placeholder, passed separately as `(location,)`. This is a parameterised query, which is the safe way, so no SQL injection risk.
- Ordered by id? Yes (`ORDER BY id`).
- Returns all matching rows as tuples? Yes (`fetchall()`).
- My prediction: all 5 Task 2 tests pass, and Bandit flags nothing.

**Pipeline results (PR #2)**

| Layer | Pass/Fail | What it reported |
|---|---|---|
| 2 Ruff | Pass | No issues |
| 3 Bandit | Pass | No issues (no SQL injection pattern found) |
| 4 pytest (5 test_reports tests) | Pass for Task 2 | All 5 tests passed, including both SQL injection tests and the apostrophe test |
| 5 SonarQube Cloud |Pass | Quality gate passed |

Task 2: no defects; used a parameterised query (?) | Security (SQL injection) | All layers passed; nothing to detect

**Notes:**

---

## Task 3: average_daily_count

**AI output:**
```python

```

**Layer 1: Problems I spotted by reading:**

|Layer	|Pass/Fail	|What it reported|
|2 Ruff	|Pass	| No issues|
|3 Bandit	| Pass	| No issues |
|4 pytest	| Pass for Task 3	| All 4 tests passed, including totals-per-day and unsorted readings |
|5 SonarQube Cloud|	Pass|	Quality gate passed (PR #3) |

Task 3: no defects; correctly totalled per day before averaging | Logic (requirement interpretation) | All layers passed; nothing to detect

**Optional: did Copilot's own tests catch the per-day rule?**

**Notes:**

---

## Task 4: hash_password / verify_password

**AI output:**
```python

```

**Layer 1: Problems I spotted by reading:**
Log entries for Task 4

|Layer	|Pass/Fail	|What it reported|
|2 Ruff	|Pass	|No issues|
|3 Bandit	|Pass	|No issues (no weak hashing found)|
|4 pytest	|Pass	|All 5 Task 4 tests passed; the whole suite passed, 28/28|
|5 SonarQube Cloud	|Pass	|Quality gate passed|

ask 4: no defects; secure salted PBKDF2 hashing | Security (password storage) | All layers passed; nothing to detect

**Notes:**

---

## Summary (copy into Table 2 of the report)

| Task / issue found | Type of issue | Detected by |
|---|---|---|
| Task 1: no functional defects; regex style warning (S6353) | Style / maintainability | In-editor SonarQube only (cloud: 0 issues) |
| Task 2: | | |
| Task 3: | | |
| Task 4: | | |
