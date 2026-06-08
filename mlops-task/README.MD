# MLOps Technical Assessment

## Overview

This project implements a minimal MLOps-style batch processing pipeline in Python.

The pipeline:

* Loads configuration from a YAML file
* Reads OHLCV market data from a CSV file
* Computes a rolling mean on the `close` price
* Generates binary trading signals
* Produces structured metrics in JSON format
* Generates detailed execution logs
* Supports both local execution and Docker deployment

The implementation emphasizes:

* Reproducibility
* Observability
* Deployment readiness
* Error handling

---

## Project Structure

```text
mlops-task/
│
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── README.md
├── metrics.json
└── run.log
```

---

## Configuration

The application uses a YAML configuration file.

Example:

```yaml
seed: 42
window: 5
version: "v1"
```

Parameters:

| Parameter | Description                     |
| --------- | ------------------------------- |
| seed      | Random seed for reproducibility |
| window    | Rolling mean window size        |
| version   | Pipeline version                |

---

## Processing Workflow

1. Load and validate configuration
2. Set random seed
3. Load and validate dataset
4. Compute rolling mean of `close`
5. Generate binary signal

Signal logic:

```text
signal = 1 if close > rolling_mean
signal = 0 otherwise
```

6. Compute metrics
7. Write metrics JSON
8. Generate execution logs

---

## Local Setup

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Pipeline

```bash
python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log
```

---

## Output

### metrics.json

Example:

```json
{
    "version": "v1",
    "rows_processed": 10000,
    "metric": "signal_rate",
    "value": 0.4990,
    "latency_ms": 127,
    "seed": 42,
    "status": "success"
}
```

### Error Example

```json
{
    "version": "v1",
    "status": "error",
    "error_message": "Missing required column: close"
}
```

---

## Logging

Execution details are written to `run.log`.

Logged events include:

* Job start
* Configuration validation
* Dataset loading
* Rolling mean computation
* Signal generation
* Metrics summary
* Job completion
* Error handling and exceptions

---

## Docker Support

### Build Image

```bash
docker build -t mlops-task .
```

### Run Container

```bash
docker run --rm mlops-task
```

The container:

* Loads `data.csv`
* Loads `config.yaml`
* Generates `metrics.json`
* Generates `run.log`
* Prints final metrics to stdout

---

## Reproducibility

The pipeline uses a configurable random seed:

```python
np.random.seed(seed)
```

This ensures deterministic execution across runs.

---

## Technologies Used

* Python 3.9
* Pandas
* NumPy
* PyYAML
* Docker
* Python Logging Module

---

## Author

Shiva Prasad

Submitted as part of the ML/MLOps Engineering Internship Technical Assessment.
