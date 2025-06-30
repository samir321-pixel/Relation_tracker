# 🧩 Relation Tracker

## 🚀 Prerequisites

Make sure the following are installed on your system:

- Python **3.10.x**
- [Poetry](https://python-poetry.org/) **v2.1.3**

---

## 🛠️ Installation Steps

Follow these steps to get the project running locally:

### Install Python 3.10

---

### Create & Activate Virtual Environment

Open your terminal or command prompt and run:

```bash
# Create virtual environment
python3.10 -m venv venv
````

```bash
# Activate virtual environment
# Windows:
venv\Scripts\activate
```

```bash
# macOS/Linux:
source venv/bin/activate
```

---

### Install Poetry (Version 2.1.3)

Use the official installation method and then install the specific version:

```bash
# Install poetry if not already installed
curl -sSL https://install.python-poetry.org | python3 -
```

```bash
# Set Poetry to specific version
poetry self update 2.1.3
```

You can verify the version using:

```bash
poetry --version
```


---

### Install Dependencies

```bash
poetry install
```

---

### Run Migrations

Before starting the development server, run the following command to apply database migrations:

```bash
poetry run --directory backend python relation_tracker_backend/manage.py runserver migrate
```

---

### Run the Development Server

```bash
poetry run --directory backend python relation_tracker_backend/manage.py runserver
```

---

## ✅ You're All Set!

You should now be able to access the application at `http://127.0.0.1:8000/` 🚀

---

### Run Test case
```bash
poetry run --directory backend pytest -s -vv  --cov=relation_tracker_app
```

### Create Test coverage
```bash
poetry run --directory backend pytest -s -vv  --cov=relation_tracker_app --cov-report=term-missing --cov-report=html
```

---

## 🧪 Performance Benchmarking with `pytest-benchmark`

We use [`pytest-benchmark`](https://pytest-benchmark.readthedocs.io/en/latest/) to track performance of critical functions (data processing, APIs, Celery tasks, etc.) and detect regressions over time.

### 🚀 Running Benchmarks

#### Run only benchmark tests:

```bash
pytest --benchmark-only
```

> Runs only tests containing the `benchmark` fixture.

#### Save a baseline benchmark:

```bash
pytest --benchmark-save=baseline
```

> Saves the current benchmark results under the name `baseline`. Useful for comparison later.

#### Compare current benchmark to a previous one:

```bash
pytest --benchmark-compare
```

> Compares your latest benchmark results with the last saved one (default: `baseline`), showing performance improvements or regressions.

---

### 📊 Benchmark Output Explained

Sample output:

```
Name (time in us)                            Min      Max     Mean   StdDev   Median   IQR   Outliers  OPS (Kops/s)  Rounds  Iterations
-------------------------------------------------------------------------------------------------------------------------------
my_function                                 25.00    30.00    27.00     1.20    26.80   1.5         0     37.04       1000       1
```

Here's what the columns mean:

| Column           | Meaning                                                             |
| ---------------- | ------------------------------------------------------------------- |
| **Name**         | Name of the benchmarked test or function                            |
| **time in µs**   | Time unit is microseconds (1 µs = 0.000001 seconds)                 |
| **Min / Max**    | Fastest and slowest single execution time                           |
| **Mean**         | Average execution time                                              |
| **StdDev**       | Standard deviation — variability in timings                         |
| **Median**       | Middle value of execution times                                     |
| **IQR**          | Interquartile range — spread of the middle 50% of the timings       |
| **Outliers**     | Number of extreme execution times (outside expected range)          |
| **OPS (Kops/s)** | Operations per second (in thousands) — higher is better             |
| **Rounds**       | Number of times the test function was called during benchmarking    |
| **Iterations**   | How many iterations each round included (usually `1` unless nested) |

---


## 🤝 Contributing

Feel free to fork, clone, or contribute via pull requests!
