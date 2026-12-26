# 📱 Telegram Dashboard

**Telegram Dashboard** is a web-based dashboard built with [Streamlit](https://streamlit.io/) and Django. It provides an interactive environment for managing, visualizing, and working with project data.

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Tech Stack](#-tech-stack)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Environment Configuration](#-environment-configuration)
- [Database Setup](#-database-setup)
- [Running the Application](#-running-the-application)
- [Project Structure](#-project-structure)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🚀 Overview

Telegram Dashboard is designed to provide a simple and interactive interface for accessing and managing application data.

The project combines Django's backend capabilities with Streamlit's interactive dashboard functionality.

## 🛠 Tech Stack

The project uses the following technologies:

- **Python** – Core programming language.
- **Django** – Backend framework and database management.
- **Streamlit** – Interactive dashboard interface.
- **Database** – Managed through Django ORM and migrations.

---

## 📋 Prerequisites

Before getting started, make sure you have the following installed:

- Python 3.9 or higher
- pip (Python package manager)
- Git
- A terminal or command-line interface

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
```

Navigate to the project directory:

```bash
cd telegram-dashboard
```

### 2. Create a Virtual Environment

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell):**

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Configuration

Make sure an `.env` file exists in the root directory of the repository.

Load the environment variables:

```bash
source .env
```

> **Note:** The `source` command is supported on Linux and macOS shells. Windows users should configure environment variables using the appropriate PowerShell commands.

**Important:** Never commit your `.env` file or expose sensitive credentials in the repository.

---

## 🗄 Database Setup

### 1. Configure Python Path

```bash
export PYTHONPATH="${PWD}"
```

### 2. Create Migrations

```bash
python src/manage.py makemigrations db
```

### 3. Apply Migrations

```bash
python src/manage.py migrate
```

---

## ▶️ Running the Application

Start the Streamlit dashboard:

```bash
streamlit run src/app.py
```

After executing the command, Streamlit will provide a local URL (usually):

```text
http://localhost:8501
```

Open this URL in your browser to access the Telegram Dashboard.

---

## 📁 Project Structure

```text
telegram-dashboard/
│
├── src/
│   ├── app.py              # Streamlit application entry point
│   ├── manage.py           # Django management script
│   └── ...
│
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (not committed)
├── .gitignore              # Git ignore rules
└── README.md               # Project documentation
```

> The structure above is illustrative. Update it according to the actual project directories and files.

---

## 🐛 Troubleshooting

### ModuleNotFoundError

Make sure `PYTHONPATH` is configured correctly:

```bash
export PYTHONPATH="${PWD}"
```

### Database Migration Errors

Verify that:

- Your database configuration is correct.
- All required environment variables are loaded.
- Django dependencies are installed.
- You are running commands from the repository root.

### Streamlit Command Not Found

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Alternatively, run Streamlit using Python:

```bash
python -m streamlit run src/app.py
```

---

## 🤝 Contributing

Contributions, suggestions, and bug reports are welcome!

To contribute:

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

## 📄 License

This project is distributed under the license specified in the repository.

If no license has been added yet, consider including an appropriate `LICENSE` file.

---

<p align="center">
  <b>Built with 🐍 Python and ❤️</b>
</p>