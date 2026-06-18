# Software QA & Testing — Assignment 3 (AITU)

![Python](https://img.shields.io/badge/python-3.x-blue)
![Selenium](https://img.shields.io/badge/tool-Selenium-43B02A)
![pytest](https://img.shields.io/badge/runner-pytest-0A9EDC)

## Overview

Assignment 3 for the **Software Quality Assurance and Testing** course at Astana IT University.
Demonstrates advanced Selenium WebDriver interactions: the `Select` class for dropdowns,
`ActionChains` for complex mouse gestures (double-click, drag-and-drop), and fluent waits.
Target site: [demoqa.com](https://demoqa.com).

## What it covers

- **`Select` class** — selecting dropdown options by visible text and by `value` attribute
- **`ActionChains`** — double-click and drag-and-drop interactions
- **`WebDriverWait` (explicit wait)** — waiting for element clickability and visibility
- **Fluent wait** — `WebDriverWait` with custom poll frequency and ignored exceptions
- Assertions on DOM state after user interactions

## Project structure

```
Assignment_3_SQAT/
├── test_assignment3.py   # Single pytest test covering all interactions
└── report.html           # pytest-html report generated after the last run
```

## Getting started

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install selenium pytest pytest-html
```

Run the test:

```bash
pytest test_assignment3.py -v --html=report.html --self-contained-html
```

> Requires Chrome and ChromeDriver. The test was developed against Brave Browser locally;
> replace `options.binary_location` or remove the line to use system Chrome.

---

Adil Ormanov — [GitHub](https://github.com/Adilforest)
