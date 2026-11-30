# DemoQA Selenium Automation Framework

Python, Selenium WebDriver and pytest tests for the DemoQA Elements, Widgets and
Interactions modules. The project uses Page Objects, external CSV test data,
pytest markers and pytest-html reports.

## Project structure

```text
demoqa_selenium_framework/
|-- pages/
|   |-- base_page.py
|   |-- elements_page.py
|   |-- widgets_page.py
|   `-- interactions_page.py
|-- tests/
|   |-- test_elements.py
|   |-- test_widgets.py
|   `-- test_interactions.py
|-- test_data/
|   `-- text_box_data.csv
|-- reports/
|   |-- README.md
|   |-- report.html
|   `-- screenshots/
|-- conftest.py
|-- pytest.ini
|-- requirements.txt
`-- README.md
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
driver. The download requires network access if no compatible driver is
available locally. WebDriver uses the `none` page-load strategy so navigation
does not wait for every third-party asset; page objects wait for the document,
controls and required widget initialization. Tests run visibly by default. Set
`SELENIUM_HEADLESS=1` in the environment for a headless run.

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

Open `reports/report.html` in a browser. Each passing test saves one PNG under
`reports/screenshots/passed/`. A failed call phase saves a timestamped PNG under
`reports/screenshots/failures/` and attaches it to the HTML report. Earlier
debugging images are kept in `reports/screenshots/development-history/` and are
not the final run.

The report checked in with this project is the 29 November 2026 headless run:
22 passed, 0 failed, 0 skipped, in 39.01 seconds.

## Week 11 demonstration order

Run the stable checks first, then open the report, and run drag-and-drop last.
Leave `SELENIUM_HEADLESS` unset so Chrome stays visible.

```bash
pytest -v -m elements -k "radio or checkbox or text_box_csv"
pytest -v -m widgets -k "select_menu or progress_bar"
```

Open `reports/report.html`.

```bash
pytest -v -m interactions -k droppable
```

## Test coverage

The suite has **18 test functions** and **22 executions**. The CSV file has
five rows, so the Text Box test runs five times: four accepted records and one
rejected email.

### Elements - 8 test functions, 12 executions

1. Submit each CSV row and check the `expected` column. Accepted rows must
   show name, email, current address, and permanent address. The rejected row
   must stay invalid and must not show a submitted email.
2. Reject malformed email using the browser's native email validity state.
3. Submit an empty Text Box and verify that no output paragraphs appear.
4. Select the Home checkbox and verify its checked state and result.
5. Select the Yes radio button.
6. Attempt the disabled No radio button and verify that it stays unselected.
7. Double-click the button and verify its confirmation.
8. Add a record and verify the name, age, email, salary, and department cells.

### Widgets - 5 test functions, 5 executions

1. Expand/verify the first accordion panel.
2. Select Green from autocomplete suggestions.
3. Set a date in the date picker.
4. Select Purple from the old-style select menu.
5. Wait for the progress bar's ARIA value to reach 100.

### Interactions - 5 test functions, 5 executions

1. Move the first sortable item onto the second and verify the order becomes Two, One, Three, Four, Five, Six.
2. Select a list item and wait until it has the active class.
3. Resize the box and verify that both width and height increase.
4. Drag the simple box and verify that it moves right and down.
5. Drop the source on the target and verify its confirmation state.

## Implementation notes

- Page objects own reusable locators, waits, scrolling and browser interactions;
  tests own scenarios and assertions.
- `test_data/text_box_data.csv` is read by pytest at collection time, and every
  row becomes an independent test execution. The `expected` column is
  `accepted` or `rejected`.
- `conftest.py` starts one Chrome instance per pytest invocation and closes it in
  a `finally` block. Chrome reuses its static asset cache under `.pytest_cache`
  between sequential invocations. Each test navigates to its own page. Passing
  tests save a screenshot, and failed call phases save a timestamped one.
- `pytest.ini` defines `elements`, `widgets` and `interactions` markers.
- DemoQA is a live practice site. If a test fails, check the current page state,
  its screenshot and the browser/driver environment before attributing the
  failure to the site.
- Pass/fail totals belong to the generated report and should be read from the
  latest actual pytest execution; they are not hardcoded in this documentation.

See [reports/README.md](reports/README.md) for report and screenshot details.
