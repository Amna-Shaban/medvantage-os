# MedVantage OS

MedVantage OS is an AI-powered smart hospital appointment scheduling and automated patient triage system. It leverages a high-performance Python asynchronous backend alongside an interactive Node.js management dashboard to optimize clinical workflows, prioritize critical cases dynamically, and streamline patient intake.

## 🚀 Key Features

- **AI-Powered Triage Engine:** Automatically analyzes patient symptoms and medical history upon intake to assign real-time urgency scores.
- **Dynamic Appointment Queueing:** Prioritizes high-urgency/critical cases automatically within the hospital scheduling queue.
- **Dual-Stack Architecture:** Combines the speed of an asynchronous Python API with the responsiveness of a Node.js dashboard.
- **Robust Validation:** Implements strict data contracts and validation schemas for secure medical data parsing.

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **Dashboard/Frontend:** Node.js, Express
- **Database & Queueing:** PostgreSQL (Relational Data), Redis (Concurrency Locks & Queue Management)

---

## 📂 Project Structure

```text
medvantage-os/
├── backend/            # FastAPI Application
│   ├── app/
│   ├── requirements.txt
│   └── main.py
├── dashboard/          # Node.js Application
│   ├── public/
│   ├── package.json
│   └── server.js
├── .gitignore
└── README.md
```
🔧 Getting Started
Follow these steps to set up and run MedVantage OS locally.

Prerequisites
Python 3.9+

Node.js (v16+)

npm (Node Package Manager)
