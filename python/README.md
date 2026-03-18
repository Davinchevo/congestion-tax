# Congestion Tax Calculator (Python)

A small Python library that calculates congestion tax fees based on vehicle type and timestamps.

## Getting Started

### 1) Install dependencies

Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
# Windows (cmd)
.\.venv\Scripts\activate.bat
```

Install required packages:

```bash
pip install -r requirements.txt
```

### 2) Run the HTTP API (optional)

A small Flask HTTP API is provided in `http_entry.py`.

```bash
python http_entry.py
```

The server will start on `http://127.0.0.1:5000`.

Example request:

```bash
curl -X POST http://127.0.0.1:5000/toll \
  -H "Content-Type: application/json" \
  -d '{"vehicle": "car", "dates": ["2013-01-02T08:00:00", "2013-01-02T08:20:00"]}'
```

Request via Postman:
POST http://127.0.0.1:5000/toll
  {
  "vehicle": "Car",
  "dates": [
    "2026-03-17T06:15:00",
    "2026-03-17T06:45:00",
    "2026-03-17T07:15:00"
  ]
}


### 3) Run the unit tests

This project uses `pytest`.

```bash
python -m pytest
```

### 4) Additional

Gothenburg_2013.json is for future implementation of usage across multiple cities. The file has currently no use, due to time limitations. Also, the unit tests present are inadequate. They need to be expanded upon in order to test edge-cases and just simple functionality. Again, this is due to time constraints.