# Test reports and screenshots

From the project root, generate a self-contained pytest-html report:

    pytest -v --html=reports/report.html --self-contained-html

The command writes actual pytest results to reports/report.html. Screenshots from
failed test call phases are saved under reports/screenshots/ and attached to the
report. Timestamped filenames preserve screenshots across runs. Existing
screenshots are retained; each report run replaces report.html.
