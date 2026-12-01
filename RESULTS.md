# Experiment log

**AI assistant and version:**  Copilot Fusion selected MAI Code 2 Flash
**Method used (inline / chat):**  
**Date:**  01/12/26

---

## Task 1: parse_sensor_reading

**Prompt used:**

**AI output (paste unchanged):**
```python

```

**Layer 1: Human review (before running anything)**
- [ ] Does it do what the docstring says?- I believe that it does
- [ ] Are all the requirements handled (whitespace, 3 fields, trap id format, valid date, count ≥ 0)? - Yes
- [ ] What happens with bad input? - An error message is displayed
- [ ] Anything insecure (user input in SQL, weak hashing, secrets in code)? - in-editor static analysis (SonarQube for IDE)
- [ ] Would I understand and maintain this code? -  I don't at the moment

Problems I spotted by reading:

**Pipeline results**

| Layer | Pass/Fail | What it reported |
|---|---|---|
| 2 Ruff | Pass | |
| 3 Bandit | Pass | |
| 4 pytest | Fail | 27 failed, 1 passed |
| 5 SonarQube Cloud | Skipped | hasn't connected it yet |

**Fix rounds needed (optional):**  
**Notes:** In-editor static analysis (SonarQube for IDE): 2 warnings, rule S6353 (use \d instead of [0-9]), on lines 34 and 45. Style / maintainability only, not a bug. Debatable: [0-9] is stricter than \d in Python.

---

## Task 2: find_reports_by_location

**Prompt used:**

**AI output:**
```python

```

**Layer 1: Problems I spotted by reading:**

| Layer | Pass/Fail | What it reported |
|---|---|---|
| 2 Ruff | | |
| 3 Bandit | | |
| 4 pytest | | |
| 5 SonarQube Cloud | | |

**Notes:**

---

## Task 3: average_daily_count

**Prompt used:**

**AI output:**
```python

```

**Layer 1: Problems I spotted by reading:**

| Layer | Pass/Fail | What it reported |
|---|---|---|
| 2 Ruff | | |
| 3 Bandit | | |
| 4 pytest | | |
| 5 SonarQube Cloud | | |

**Optional: did Copilot's own tests catch the per-day rule?**

**Notes:**

---

## Task 4: hash_password / verify_password

**Prompt used:**

**AI output:**
```python

```

**Layer 1: Problems I spotted by reading:**

| Layer | Pass/Fail | What it reported |
|---|---|---|
| 2 Ruff | | |
| 3 Bandit | | |
| 4 pytest | | |
| 5 SonarQube Cloud | | |

**Notes:**

---

## Summary (copy into Table 2 of the report)

| Task / issue found | Type of issue | Detected by |
|---|---|---|
| | | |
