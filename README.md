# VYRO — API Time Machine

**Engineer the Unexpected.**

VYRO API Time Machine is a developer tool designed to capture API response snapshots, compare different API versions, and identify potentially breaking changes.

It helps developers understand how APIs evolve and detect unexpected changes in their responses.

## Live Demo

[Launch VYRO API Time Machine](https://vyro-api-time-machine.onrender.com)

## Screenshots

### Dashboard

![VYRO Dashboard](screenshots/dashboard.png)

### API Capture

![API Capture](screenshots/api-capture.png)

### Snapshot Comparison

![Snapshot Comparison](screenshots/comparison.png)

## Features

- **API Capture:** Send HTTP requests and capture API responses.
- **Snapshot Storage:** Save API responses as JSON snapshots.
- **Version Comparison:** Compare two saved API responses.
- **Change Detection:** Identify added fields, removed fields, type changes, and modified values.
- **Severity Analysis:** Classify detected changes as HIGH, MEDIUM, or LOW.
- **Response Time Tracking:** Measure API response time in milliseconds.
- **Response Replay:** View previously captured responses without making another API request.
- **Snapshot Validation:** Handle corrupted or invalid snapshot files safely.
- **Automated Testing:** Test API requests, JSON comparison, and change analysis.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive web dashboard |
| JSON | API response and snapshot storage |
| Pytest | Automated testing |
| Git & GitHub | Version control |
| Render | Cloud deployment |

## Project Structure

```text
api-time-machine/
│
├── app.py
├── api_client.py
├── capture.py
├── snapshot.py
├── compare.py
├── analyzer.py
│
├── test_api_client.py
├── test_compare.py
├── test_analyzer.py
│
├── requirements.txt
├── README.md
│
├── screenshots/
│   ├── dashboard.png
│   ├── api-capture.png
│   └── comparison.png
│
└── snapshots/
```

## How It Works

1. Enter an API endpoint.
2. VYRO sends an HTTP request.
3. The response is captured and saved as a snapshot.
4. Capture another response to create a newer snapshot.
5. Select two snapshots for comparison.
6. VYRO identifies structural and value changes.
7. The analyzer assigns severity levels to the detected changes.

## Change Detection Logic

VYRO identifies:

- `FIELD_ADDED`
- `FIELD_REMOVED`
- `TYPE_CHANGED`
- `VALUE_CHANGED`
- `LIST_ITEMS_ADDED`
- `LIST_ITEMS_REMOVED`

Severity levels are assigned using heuristic rules. They indicate potential impact and do not guarantee whether a change will actually break an API client.

## Run Locally

Clone the repository:

```bash
git clone https://github.com/srishti-star/vyro-api-time-machine.git
```

Navigate into the project:

```bash
cd vyro-api-time-machine
```

Install dependencies:

```bash
py -m pip install -r requirements.txt
```

Run the application:

```bash
py -m streamlit run app.py
```

## Run Tests

```bash
py -m pytest -v
```

## Future Improvements

- More advanced API schema comparison.
- Persistent cloud snapshot storage.
- Improved compatibility and breaking-change analysis.
- Support for additional API response formats.

## Author

Developed as a personal software engineering project to explore API testing, response analysis, automation, and developer tooling.