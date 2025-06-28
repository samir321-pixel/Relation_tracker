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

### Run Test case
```bash
poetry run --directory backend pytest -s -vv  --cov=relation_tracker_app
```

### Create Test coverage
```bash
poetry run --directory backend pytest -s -vv  --cov=relation_tracker_app --cov-report=term-missing --cov-report=html
```

## ✅ You're All Set!

You should now be able to access the application at `http://127.0.0.1:8000/` 🚀

---

## 🤝 Contributing

Feel free to fork, clone, or contribute via pull requests!
