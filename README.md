
# Log Analyzer

A powerful log-analysis application that processes `.txt` log files following the format:

```
[YYYY-MM-DD HH:MM:SS] LEVEL ENDPOINT(optional) MESSAGE(optional) (response time: X ms)
```

This tool analyzes logs, visualizes key performance metrics, and generates an **AI-powered report** using the **Gemini API**.
It provides both backend APIs (FastAPI) and an interactive UI (Streamlit).

---

## Features

### Log Parsing & Processing

* Reads `.txt` logs using the specified format.
* Extracts timestamp, log level, endpoint, message, and response time.
* Cleans, structures, and stores data using **pandas**.

### Metrics Extraction

Automatically computes important insights such as:

* Total logs
* Info / Warning / Error count
* Average and total response time
* Most frequently used endpoints
* Peak traffic hours

### Interactive Data Visualization

Built with **Plotly** for clean charts:

* Log level distribution (Pie chart / Bar chart)
* Response time trends
* Endpoint hit frequency
* Traffic timeline graph

### AI-Generated Report

Uses **Gemini API** to generate a smart and readable report including:

* Summary of metrics
* Performance breakdown
* Error analysis
* Bottleneck identification
* Recommendations for optimization

### User Interface (Streamlit)

* Upload log files
* View charts
* Read AI-generated insights

---

## 🛠 Tech Stack

| Layer           | Technology            |
| --------------- | --------------------- |
| Backend         | **FastAPI**           |
| Frontend/UI     | **Streamlit**         |
| AI              | **Google Gemini API** |
| Data Processing | **pandas**            |
| Visualization   | **Plotly**            |
| Language        | **Python**            |

---

## Project Structure
I make this project folder raw so anyone can use the project and convert this into CLI tool or working server.
Below is the folder structure I use

```
log-analyzer/
│
├── app/
│   ├── __pycache__/               # Auto-generated Python cache
│   ├── analyzer.py                # Core logic for metrics analysis
│   ├── config.py                  # Configuration & environment variables
│   ├── fastapi_app.py             # FastAPI backend main file
│   ├── parser.py                  # Log file parser
│   ├── utils.py                   # Helper utilities
│   │
│   └── lib/
│       ├── __pycache__/           # Auto-generated cache
│       ├── __init__.py
│       └── gemini_service.py      # Gemini API integration
│
├── client/
│   └── app.py                     # Streamlit UI
│
├── data/
│   ├── logs.txt                   # Sample Log for testing 
│   ├── long_log_1500.txt          # Sample Log for testing
│   └── second_logs.txt            # Sample Log for testing
│
├── output/
│   └── final_metrics.json         # Generated metrics result
│
├── .env                           # Environment variables (API keys)
├── .env.sample                    # Sample enviroment file
├── .gitignore                     # Ignore unnecessary files
├── main.py                        # main file to run the application via command line
├── README.md                      # Project documentation
└── requirements.txt               # Package dependencies

```
---

## How the System Works

1. User upload log file.
2. File is sent to FastAPI backend.
3. Backend parses logs → converts to pandas DataFrame.
4. Metrics are generated.
5. Plotly visualizations are created in Streamlit.
6. Gemini API produces an AI-based performance report.
7. User can download report (PDF/Markdown/Raw text).

---

## Installation & Setup

### Create virtual environment

```
python -m venv virtual_folder_name(eg .venv)
```

### Activate

* Windows: `.venv\Scripts\activate`
* Mac/Linux: `source .venv/bin/activate`
* Bash: `source .venv/bin/activate`

### Install dependencies

```
pip install -r requirements.txt
```

### Start FastAPI backend

```
uvicron app.fastapi_app:app --reload
```

### Start Streamlit UI

```
streamlit run client/app.py
```

---

## Log Format Example

```
[2025-03-15 14:32:10] INFO /login User logged in (response time: 120 ms)
[2025-03-15 14:32:12] ERROR /orders Failed to fetch data (response time: 450 ms)
```

---

## Contributing

Feel free to fork, modify, or improve this project! for more detail guide reffer the contributing guide
