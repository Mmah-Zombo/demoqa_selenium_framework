# DemoQA Selenium Automation Framework

Python, Selenium WebDriver and pytest tests for the DemoQA Elements, Widgets and
Interactions modules. The project uses Page Objects, external CSV test data,
pytest markers and pytest-html reports.

## Project structure

```text
demoqa_selenium_framework/
├── pages/
│   ├── base_page.py
│   ├── elements_page.py
│   ├── widgets_page.py
│   └── interactions_page.py
├── tests/
│   ├── test_elements.py
│   ├── test_widgets.py
│   └── test_interactions.py
├── test_data/
│   └── text_box_data.csv
├── reports/
│   ├── README.md
│   ├── report.html
│   └── screenshots/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Requirements and installation

- Python 3.10 or newer
- Google Chrome
- Internet access to DemoQA and, on the first Selenium run, Selenium Manager's
  matching ChromeDriver download if no compatible driver is already installed

From Windows PowerShell in the project directory:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks virtual environment activation, use Command Prompt:

```cmd
py -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Selenium 4 uses Selenium Manager to locate or download a compatible browser
driver. The driver download requires network access if no compatible driver is
available locally. Chrome does not wait for third-party resources before
returning from navigation; page objects wait for the document and each control
they use. Tests run visibly by default. Set `SELENIUM_HEADLESS=1` in the
environment for a headless run.

## Run tests

Run all modules from the project root:

```bash
pytest -v
```

Run each module independently:

```bash
pytest -v -m elements
pytest -v -m widgets
pytest -v -m interactions
```

Create or refresh the self-contained HTML report:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

Open `reports/report.html` in a browser. Failed test call phases also save a PNG
under `reports/screenshots/` and attach the image to the HTML report. Screenshot
filenames include a timestamp so a later run does not replace earlier evidence.

## Test coverage

The suite has **16 test functions** and **18 executions** with the current CSV
file (three CSV rows produce three separate text-box executions).

### Elements — 6 test functions, 8 executions

1. Submit valid text-box data from each CSV row.
2. Reject malformed email using the browser's native email validity state.
3. Select the Home checkbox and verify its checked state and result.
4. Select the Yes radio button.
5. Double-click the button and verify its confirmation.
6. Add a record and verify its displayed table row.

### Widgets — 5 test functions, 5 executions

1. Expand/verify the first accordion panel.
2. Select Green from autocomplete suggestions.
3. Set a date in the date picker.
4. Select Purple from the old-style select menu.
5. Wait for the progress bar's ARIA value to reach 100.

### Interactions — 5 test functions, 5 executions

1. Reorder sortable list items.
2. Select a list item.
3. Resize the box and verify its dimensions change.
4. Drag the simple box and verify its position changes.
5. Drop the source on the target and verify its confirmation state.

## Implementation notes

- Page objects own reusable locators, waits, scrolling and browser interactions;
  tests own scenarios and assertions.
- `test_data/text_box_data.csv` is read by pytest at collection time, and every
  row becomes an independent test execution.
- `conftest.py` starts one Chrome instance per pytest invocation and closes it in
  a `finally` block. Each test navigates to its own page, and failed test call
  phases capture screenshots.
- `pytest.ini` defines `elements`, `widgets` and `interactions` markers.
- DemoQA is a live practice site. If a test fails, check the current page state,
  its screenshot and the browser/driver environment before attributing the
  failure to the site.
- Pass/fail totals belong to the generated report and should be read from the
  latest actual pytest execution; they are not hardcoded in this documentation.

See [reports/README.md](reports/README.md) for report and screenshot details.
