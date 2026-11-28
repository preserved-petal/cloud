# GCODE competitive landscape — 28 November 2026

## Reading copies

- [Complete report — PDF](gcode-competitive-landscape.pdf): 37 pages, with clickable source citations.
- [Report text](pdf-text.txt): searchable text extracted from the PDF.
- [HTML source](gcode-competitive-landscape.html): download and open in a browser; GitHub does not serve this as a rendered website.
- [Cover preview](cover-preview.png).

## Editable comparisons and evidence

- [Competitor comparison](competitor-comparison.csv): all 24 platforms, capability classifications, published models, implications, boundaries and source URLs.
- [Source register](source-register.csv): all 48 primary-source pages and access limitations.
- [UAT homepage observation](uat-home-observed.json), [public-page observations](uat-pages-observed.json), and [homepage screenshot](uat-home.png).
- [Report metadata](report-metadata.json) and [render validation](render-validation.json).

The evidence distinguishes live features from planned scope, public product claims from tested functionality, and analyst proposals from observed results. Commercial figures are published-page snapshots, not checkout quotes. Illustrative financial scenarios are explicitly assumptions rather than GCODE actuals.

## Rebuild

Python 3 builds the report HTML and CSVs using only the standard library. Node.js and Playwright render the PDF.

```sh
cd reports/gcode-competitive-2026-11-28
python3 build_report.py
npm install
npx playwright install chromium
node render-report.cjs
```

`research_data.py` contains the source register and platform assessments. `build_report.py` contains the analysis and assembles the report. `render-report.cjs` generates the PDF and checks for missing anchors, incorrect profile/source counts and layout overflow.

The optional public-site observation scripts are `discover.cjs` and `map-uat.cjs`. Running them contacts the live UAT website and overwrites the observation files; the site can differ from the original research snapshot. They do not authenticate or submit forms.

Temporary PDF-layout extracts and Python cache files are excluded from the published package. Original observations and source scripts are retained for traceability.
