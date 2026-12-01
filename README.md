# Trust, but Verify: demo

A small experiment for the Software Tools CA2 report. GitHub Copilot writes four small
PestPatrol functions. Each one then goes through a **layered verification pipeline**, and you
record which layer catches which problem.

| Layer | What it is | Tool |
|---|---|---|
| 1 | Human code review | You (checklist in `RESULTS.md`) |
| 2 | Linting | Ruff |
| 3 | Security scanning | Bandit |
| 4 | Unit tests written from the requirements | pytest |
| 5 | Static analysis and quality gate | SonarQube Cloud |
| Gate | Nothing merges unless every layer passes | GitHub Actions + branch protection |

## The four tasks

| Task | File | What it tests |
|---|---|---|
| 1. Parse a sensor reading | `src/pestpatrol/sensor.py` | Input validation and edge cases |
| 2. Find reports by location | `src/pestpatrol/reports.py` | Security (SQL injection) |
| 3. Average daily pest count | `src/pestpatrol/sensor.py` | Logic: does the AI follow the requirement exactly? |
| 4. Hash and verify a password | `src/pestpatrol/accounts.py` | Security (weak or unsalted hashing) |

The **docstrings are the requirements**. The **tests were written from the requirements
before any AI code existed**, which is one of the recommendations your report argues for.
Don't edit the docstrings or tests during the experiment.

---

## Part A: Setup (about 1–2 hours, once)

### 1. Get Copilot (free for students)
1. Apply for the **GitHub Student Developer Pack** at education.github.com using your MTU email.
   Approval can take a few days, so **do this today**.
2. Until it's approved, the **Copilot Free** plan works too (it has a monthly limit, which is
   plenty for this).
3. Install **VS Code**, then the **GitHub Copilot** and **GitHub Copilot Chat** extensions, and
   sign in.

### 2. Install Python locally (optional but useful)
Python 3.11 or newer. Then, in this folder:
```bash
pip install -r requirements-dev.txt
pytest            # runs the tests
ruff check src tests
bandit -r src
```

### 3. Create the GitHub repository
1. On GitHub, create a **new public repository**, e.g. `pestpatrol-ai-verification-demo`
   (public = SonarQube Cloud and branch protection are free).
2. Upload or push all the files in this folder, **including the hidden `.github` folder**.
3. Open the **Actions** tab. The pipeline runs automatically, and most tests fail because the
   functions aren't written yet. That's your **baseline**. Take a screenshot.

### 4. Connect SonarQube Cloud
1. Go to sonarcloud.io and sign in with GitHub.
2. Import your organisation, then **Analyze new project** and choose the repo.
3. In the project: **Administration → Analysis Method**. Turn **off** *Automatic Analysis*
   (the pipeline does the analysis instead).
4. Create a token: **My Account → Security → Generate token**.
5. In GitHub: **repo Settings → Secrets and variables → Actions → New repository secret**.
   Name it `SONAR_TOKEN` and paste the token.
6. Edit `sonar-project.properties` and replace the organisation key and project key with the
   ones SonarQube Cloud shows on the project's **Information** page. Commit.

(The pipeline skips the SonarQube step if there's no token, so the other layers still work
while you set this up. Menu names on SonarQube Cloud can move around a little.)

### 5. Turn on the quality gate (branch protection)
**Settings → Branches → Add branch protection rule** (or **Rules → Rulesets**) for `main`:
- Tick **Require a pull request before merging**.
- Tick **Require status checks to pass**, and add the `verify` check.

Now AI-generated code **cannot reach `main` without passing every layer**. Screenshot this
setting, because it's the "CI/CD as a quality gate" evidence for section 3.5.

---

## Part B: The experiment (about 2–3 hours)

Repeat these steps for **each task (1–4)**:

1. **Create a branch**, e.g. `ai/task-1`.
2. **Generate the code.** Open the file, delete the `raise NotImplementedError` line inside the
   function, and let Copilot write it. Use one of these methods, and use the *same* one for all
   tasks:
   - *Inline:* put the cursor in the empty function body and accept Copilot's suggestion (Tab).
   - *Chat:* in Copilot Chat, type: `Implement the function <name> in this file according to its docstring.`
3. **Accept the first suggestion without changing it.** This is important for a fair
   experiment: you're testing the AI, not yourself. Screenshot the prompt and the output, and
   paste the code into `RESULTS.md`.
4. **Layer 1, human review:** *before* running anything, read the code and fill in the review
   checklist in `RESULTS.md`. Write down what you think is wrong, if anything.
5. **Commit, push, and open a pull request** into `main`.
6. **Watch the pipeline** in the PR's *Checks* tab. For each layer, note pass or fail and the
   message. Screenshot the run and the SonarQube Cloud results.
7. **Record everything in `RESULTS.md`.**
8. *(Optional fix round)* Paste the failure messages into Copilot Chat and ask it to fix the
   code. Count how many rounds it takes to pass. Merge once it passes.

### Optional extras (good for critical evaluation)
- **AI-generated tests (links to Schäfer et al., 2024):** for Task 3, ask Copilot Chat to
  `Write pytest tests for average_daily_count`. Do its tests catch the per-day rule? If
  Copilot's code *and* Copilot's tests share the same misunderstanding, that's a strong
  finding: it's why tests should come from requirements.
- **Compare a second assistant:** run Task 2 or Task 4 with a different AI assistant and
  compare.
- **Repeat a task 2–3 times:** AI output varies between runs, so note whether the mistakes
  are consistent.

---

## Important for the report
- **Copilot might get some tasks right.** That's a valid finding too: report it honestly.
  The point is to show *which layers would have caught problems*, and that you can't know the
  code is right *without* those layers.
- Be honest about limits in your Approach section: 4 small tasks, one language, one assistant.
  This is a demonstration, not proof.
- Keep your screenshots: the PR checks page, the SonarQube dashboard, and the branch protection
  setting. The pipeline screenshot can be Fig. 1, or a figure in Findings.
- Your results go into **Table 2** of the report.
