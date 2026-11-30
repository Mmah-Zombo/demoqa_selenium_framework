# Test reports and screenshots

From the project root, generate a self-contained pytest-html report:

    pytest -v --html=reports/report.html --self-contained-html

The command writes the pytest results to `reports/report.html`.

- `screenshots/passed/` keeps one image per passing test. A later run replaces
  that test's image.
- `screenshots/failures/` keeps a timestamped image when a test fails during
  its call phase. The same image is attached to the HTML report.
- `screenshots/development-history/` keeps screenshots from earlier debugging.
  Those images are not the final submitted run.
- `screenshots/figures/` holds four cropped images used in the written report
  and the slides. They are taken from the passing run.

The submitted `report.html` is the 29 November 2026 run: 22 passed, 0 failed,
0 skipped, in 39.01 seconds.
