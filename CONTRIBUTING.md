
# Contributing to Log Analyzer

Thank you for considering contributing to **Log Analyzer**
Contributions are welcome and appreciated — whether it’s fixing bugs, improving documentation, or adding new features.

This guide will help you get started.

---

## How to Contribute

### 1. Fork the Repository

Click the **Fork** button on GitHub and clone your fork locally:

```
git clone https://github.com/Harshsharma1712/log-analyzer.git
cd log-analyzer
```

---

### 2. Create a New Branch

Always work on a separate feature/fix branch:

```
git checkout -b feature-new-chart
```

Use meaningful branch names, such as:

* `feature-ai-enhancement`
* `bugfix-response-time-calculation`
* `docs-readme-update`

---

### 3. Set Up Development Environment

Create a virtual environment:

```
python -m venv venv
```

Activate:

* Windows: `venv\Scripts\activate`
* Mac/Linux: `source venv/bin/activate`
* Bash: `source venv/bin/activate`

Install dependencies:

```
pip install -r requirements.txt
```

Start backend:

```
uvicron app.fastapi_app:app --reload
```

Start frontend:

```
streamlit run client/app.py
```

## Coding Guidelines

### Commit Message Format

Use clean, descriptive commit messages:

```
feat: added endpoint traffic chart
fix: corrected parsing issue for missing endpoint
docs: updated README with new setup steps
refactor: optimized response time calculation
```

---

## Submitting a Pull Request (PR)

1. Push your branch:

```
git push origin feature-you-feature
```

2. Create a **Pull Request** from GitHub.

3. Follow this PR template:

**PR Title:**
`feat: add new chart for log level distribution`

**PR Description Should Include:**

* What changes you made
* Why the change is needed
* Any testing steps
* Screenshots (if UI-related)

---

## Code of Conduct

By participating in this project, you agree to maintain a respectful and positive environment for all contributors.

---

## Need Help

Feel free to open an issue with questions, ideas, or suggestions.
We’re happy to help you get started!