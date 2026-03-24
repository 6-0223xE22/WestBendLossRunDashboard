# LossRun ClaimDash

A Streamlit web application for uploading loss run PDF reports to Azure Blob Storage and accessing real-time Power BI dashboards for claims analysis.

> **Internal Use Only** — © 2025 Coforge

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Project Structure](#project-structure)
- [Local Setup](#local-setup)
- [Environment Variables](#environment-variables)
- [Running the App](#running-the-app)
- [Deployment](#deployment)
- [Usage Guide](#usage-guide)

---

## Overview

**LossRun ClaimDash** is an internal tool that enables insurance/claims professionals to:

1. Upload one or more PDF loss run reports through a simple browser-based interface.
2. Store those reports securely in Azure Blob Storage with automatic timestamp-based naming.
3. Access a linked Power BI dashboard to analyze the data in real time.

---

## Features

- 📤 **Multi-file PDF upload** — select and upload multiple loss run PDFs in a single session.
- 🕒 **Automatic timestamping** — each uploaded file is stored as `YYYYMMDD_HHMMSS_<original_filename>.pdf`, preventing name collisions.
- 🗂️ **Upload history** — the five most recently uploaded files are displayed in the session for quick reference.
- 📊 **Power BI dashboard link** — one-click access to the embedded Power BI report.
- ✅ **Per-file status feedback** — success and error messages are shown for each individual file.
- 🎨 **Custom branding** — Coforge brand colors (dark blue `#082340` and orange `#F7630C`) with company logo.

---

## Tech Stack

| Technology | Version | Purpose |
|---|---|---|
| Python | 3.10 | Primary language |
| [Streamlit](https://streamlit.io/) | latest | Interactive web UI |
| [azure-storage-blob](https://pypi.org/project/azure-storage-blob/) | latest | Azure Blob Storage SDK |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | latest | `.env` file support for local development |
| GitHub Actions | — | CI/CD pipeline |
| Azure Web Apps | — | Production hosting |

---

## Prerequisites

- **Python 3.10+** — [Download](https://www.python.org/downloads/)
- **pip** — comes with Python
- **Azure Storage account** with a Blob container ready to receive uploads
- **Power BI Pro License** — required to open the embedded dashboard
- *(Optional)* An Azure Web App configured for Python deployment

---

## Project Structure

```
WestBendLossRunDashboard/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── Logo.png                        # Company logo asset
├── .streamlit/
│   └── config.toml                 # Streamlit theme (light mode)
├── .github/
│   └── workflows/
│       └── master_westbendlossrundashboard.yml  # CI/CD pipeline
└── .gitignore
```

---

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/6-0223xE22/WestBendLossRunDashboard.git
cd WestBendLossRunDashboard
```

### 2. Create and activate a virtual environment *(recommended)*

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root (it is already listed in `.gitignore` and will **not** be committed):

```env
AZURE_STORAGE_CONNECTION_STRING=DefaultEndpointsProtocol=https;AccountName=...
AZURE_STORAGE_CONTAINER_NAME=loss-run-reports
```

See [Environment Variables](#environment-variables) for details on each variable.

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `AZURE_STORAGE_CONNECTION_STRING` | ✅ Yes | Full connection string for the Azure Storage account. Found in the Azure portal under **Storage account → Access keys**. |
| `AZURE_STORAGE_CONTAINER_NAME` | ✅ Yes | Name of the Blob container where PDF files will be stored (e.g. `loss-run-reports`). |

The application will display an error and stop if either variable is missing or blank.

---

## Running the App

```bash
streamlit run app.py
```

The app will be available at **http://localhost:8501** by default.

To use a different port:

```bash
streamlit run app.py --server.port 8080
```

---

## Deployment

The repository includes a GitHub Actions workflow (`.github/workflows/master_westbendlossrundashboard.yml`) that automatically deploys to the **westbendlossrundashboard** Azure Web App on every push to the `master` branch.

### Deployment steps (automated)

1. Push changes to the `master` branch.
2. GitHub Actions builds the Python 3.10 environment and packages the application.
3. The package is deployed to the Azure Web App.

### Manual deployment

If you need to deploy manually, you can use the [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/) or the Azure portal to push the application zip to the target Web App.

### Required GitHub secrets

The following secret must be set in **GitHub → Repository → Settings → Secrets and variables → Actions**:

| Secret | Description |
|---|---|
| `AZUREAPPSERVICE_PUBLISHPROFILE_*` | Azure Web App publish profile (XML). Download from the Azure portal under **Web App → Get publish profile**. |

---

## Usage Guide

1. **Open the app** in your browser (local: `http://localhost:8501`; production: the Azure Web App URL).
2. **Upload PDFs** — click *Browse files* (or drag and drop) in the **Upload PDF Files** panel. Multiple files can be selected at once.
3. **Click "🚀 Upload & Process"** — each file is uploaded to Azure Blob Storage. A success or error message appears per file.
4. **Review recent uploads** — the five most recently uploaded files are listed below the upload button, showing the original name, the timestamped blob name, and the upload time.
5. **Open the dashboard** — click **🔍 Open Dashboard in Power BI** to open the embedded Power BI report in a new tab.
   > A valid **Power BI Pro License** is required to view the dashboard.
