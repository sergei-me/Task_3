UI + API Automation Testing Project (Selenium, Pytest, Allure)

🚀 This project contains automated UI and API tests for the Stellar Burgers application using:

Python + Pytest

Selenium WebDriver

Page Object Model (POM)

Allure reports


📂 Project Structure
.
├── locators/               # Web element locators
├── pages/                  # Page Object classes
├── tests/                  # Test cases
├── helpers/                # Utils & constants
├── config.py               # URLs, environment config
├── requirements.txt        # Dependencies
└── README.md

🛠 Installation
python -m venv .venv
source .venv/bin/activate    # Linux/Mac
.venv\Scripts\activate       # Windows


pip install -r requirements.txt
🧪 Run Tests
Run all tests
pytest
Run only UI tests
pytest tests/test_main_page.py
Run tests for specific browser
pytest --browser chrome
pytest --browser firefox
📊 Allure Reports
Run tests and collect Allure results
pytest --alluredir=allure-results
Generate HTML report
allure generate allure-results --clean -o allure-report
Open report in browser
allure open allure-report
Alternatively — serve report directly
allure serve allure-results

📎 allure-results/ and allure-report/ are ignored in git.

🧹 Useful Commands

Clean Selenium cache manually (if browsers behave unstable):

Chrome:  chrome://settings/clearBrowserData
Firefox: about:preferences#privacy
🧱 Technologies

Python 3.x

Selenium WebDriver

Pytest

Allure

Requests (API)

Page Object Model

✅ Status

✔️ UI flow tests ✔️ API tests ✔️ Allure reporting ✔️ Cross-browser (Chrome/Firefox)

Автор Межов Сергей
25 группа, курс Автоматизатор тестирования Python
