# Selenium final project

Stepik course final project: automated browser tests for the demo bookstore using Selenium, Pytest and Page Object.

## Run

Install Python 3.9+ and Google Chrome (or Firefox), then:

```bash
pip install -r requirements.txt
pytest -v --language=en
pytest -v --language=en -m need_review
pytest -v --language=fr --browser_name=chrome
```

Each test uses a fresh browser. Selenium Manager resolves the driver. Set the HEADLESS environment variable to run without a graphical window. The project uses generated test accounts and the public training site.

Known expected failures: offer7 modifies the success message; two negative tests deliberately expect the success message not to appear or to disappear.

Page objects and locators are in pages/. Tests are separated by main and product page.

Browser execution depends on the availability of the training site and installed browser.
