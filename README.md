# Website Traffic Analysis Report

A runnable Python starter project for exploring website traffic events from a CSV file. It calculates traffic KPIs, popular pages, event-type counts, traffic sources, and daily activity, then exports a JSON report.

> **Dataset note:** The included CSV is synthetic sample data for demonstrating the code. Replace it with your own dataset using the same column names before drawing conclusions about a real website.

## Features

- Reads and validates website event data from CSV.
- Calculates total events, unique sessions, pageviews, clicks, and click-through rate.
- Lists the most-viewed pages and traffic-source counts.
- Summarizes daily traffic.
- Exports results to a JSON file.
- Includes unit tests and a GitHub Actions workflow.

## CSV format

The input file must contain these columns:

| Column | Description |
|---|---|
| timestamp | Event date and time (ISO format) |
| session_id | Session identifier |
| page | Page path, such as `/products` |
| event_type | Event name, such as `pageview` or `click` |
| source | Traffic source, such as `google`, `direct`, or `social` |

## Run locally

Requires Python 3.10 or newer. The analysis uses only the Python standard library, so no third-party package installation is needed.

```bash
git clone https://github.com/aruthra03v30/WEBSITE-TRAFFIC-ANALYSIS-REPORT.git
cd WEBSITE-TRAFFIC-ANALYSIS-REPORT
python traffic_analysis.py --input data/sample_website_traffic.csv --output outputs/traffic_summary.json
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
.
├── data/
│   └── sample_website_traffic.csv
├── tests/
│   └── test_traffic_analysis.py
├── .github/workflows/
│   └── python-tests.yml
├── traffic_analysis.py
└── requirements.txt
```

## Interpreting the metrics

The click-through rate in this starter is calculated as clicks divided by pageviews. This is a simple event-based indicator, not a unique-user conversion rate. Confirm that the event definitions in your real dataset match this calculation before reporting it.

## Author

**Aruthra V. S** — MCA Student  
[GitHub profile](https://github.com/aruthra03v30)


## 📊 Sample Dashboard

![Website traffic dashboard](website_traffic_dashboard.svg)

*This visual is generated from the ten-row synthetic sample CSV included in this repository. It demonstrates event, page, and source summaries; it is not a result from a live website or the original project dataset.*
