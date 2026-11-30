
# 🚀 Placement Cell Management System

Welcome to my Placement Management project setup guide. Follow these instructions step-by-step to start all backend services, task queues, caches, the frontend interface, and the mail testing server.

---
## 🎥 Video Walkthrough

[video](https://youtu.be/4GQXumLoEJs)

---


## 🛠️ Prerequisites

Ensure you have the following installed on your machine before starting:
* **Python 3.10+**
* **Vue.js & npm**
* **Redis Server** (Local installation or Docker)
* **Mailpit** (SMTP testing tool)

---

## 📂 Project Architecture Overview
```text
your-project-folder/
├── backend/            # Flask API, Celery Tasks, & Database Models
├── frontend/           # Vue.js Frontend App
└── (Root Folder)       # Launch Mailpit from here
```

---

## 🚀 Getting Started

Open separate terminal windows or tabs for each service to keep them running simultaneously.

### 1. Backend Setup & Services

#### Step 1A: Initialize Backend & Environment
Navigate to the backend directory, create a virtual environment, and install dependencies.
```bash
# Move to backend folder
cd backend

# Create a virtual environment
python3 -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate

# Install required Python packages
pip install -r requirements.txt
```

#### Step 1B: Start the Redis Cache Server
Ensure your local Redis server is active before starting the application components.
```bash
# Start Redis server locally
redis-server
```

#### Step 1C: Run the Flask API Application
```bash
# Ensure your virtual environment is active inside /backend
python3 app.py
```
*The API server will typically start running on `http://127.0.0.1:5000`.*

#### Step 1D: Start the Celery Worker
The worker processes background tasks like async database queries and email dispatches.
```bash
# Run Celery worker (Windows users add: -P threads)
celery -A celery_worker.celery_app worker --loglevel=info
```

#### Step 1E: Start Celery Beat
The beat scheduler manages recurring periodic tasks (e.g., daily deadlines, weekly reports).
```bash
celery -A celery_worker.celery_app beat --loglevel=info
```

---

### 2. Frontend Setup

Open a **new terminal tab**, navigate to the frontend directory, install JavaScript dependencies, and boot the hot-reloading development server.

```bash
# Navigate to the frontend directory from the project root
cd frontend

# Install all npm dependencies (Vue, Router, etc.)
npm install

# Start the local development server
npm run dev
```
*The terminal will provide a local URL, typically `http://localhost:5173`, to view the app.*

---

### 3. Mail Testing Server (Mailpit)

Open a **new terminal tab**, navigate to the **root folder** of the project (outside both `backend` and `frontend`), and launch Mailpit to capture all emails sent during testing.

```bash
# Ensure you are in the main project folder root
cd ..

# Start Mailpit
mailpit
```
* Access the **Mailpit Web UI Dashboard** at `http://localhost:8025` to inspect outgoing emails without spamming real accounts.


---

## ⚡ Quick Troubleshooting

* **Celery Task Failures**: Ensure Redis is running (`redis-cli ping` should return `PONG`).
* **CORS Blocked Errors**: Double-check that `flask-cors` is configured to allow origins from your frontend local dev server URL.
* **Database Errors**: Run your migrations or seed initial data before executing search/filter route workflows.


