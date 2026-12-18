\# Mumzworld QA Automation (Python + Playwright + Appium)



Automated end-to-end test suite for \*\*Mumzworld\*\* (UAE store: `https://www.mumzworld.com/en`) built with \*\*Python\*\*, \*\*Pytest\*\*, and \*\*Playwright\*\*, with shared assertion logic structured for \*\*Appium\*\* mobile reuse.



\## Project Structure

```text

mumzworld-qa-automation/

├── .env.example          # Environment variable template (no real secrets)

├── .gitignore            # Excludes .env, venv/, cache, and reports/

├── pytest.ini            # Sets pythonpath=. and testpaths=tests

├── requirements.txt      # Pinned Python dependencies

├── config/

│   └── settings.py       # Centralized configuration loader (.env)

├── core/

│   └── assertions.py     # Shared verification logic for Web \& Mobile

├── pages/                # Web Page Object Model (Playwright)

│   ├── base\_page.py

│   ├── home\_page.py

│   ├── auth\_page.py

│   ├── product\_page.py

│   └── cart\_page.py

├── screens/              # Mobile Screen Object Model placeholder (Appium)

└── tests/

&#x20;   ├── conftest.py       # Fresh browser context per test + failure screenshots

&#x20;   ├── web/

&#x20;   │   ├── test\_web\_signin.py  # Flow A1: Sign In

&#x20;   │   └── test\_web\_cart.py    # Flow A2: Search -> Product -> Add to Cart

&#x20;   └── app/              # Mobile test suites placeholder (Appium)

