# Spec2System AI

### Transforming Natural Language Software Ideas into Structured Development Blueprints

## About the Project

Spec2System AI converts software ideas written in natural language into structured development blueprints to help developers plan their applications.

## Features

- User Sign Up and Sign In
- Interactive Dashboard
- Natural Language Idea Input
- Functional Requirements Generation
- Non-Functional Requirements Generation
- Technology Stack Recommendations
- Database Schema Generation
- API Specifications
- System Architecture
- Development Roadmap
- Project History
- PDF Export

## Technology Stack

**Frontend:** React.js, JavaScript, CSS, Vite

**Backend:** Python, FastAPI

**Tools:** Visual Studio Code, Git, GitHub

## Project Structure

- `frontend/` – User interface
- `backend/` – Backend API and blueprint generation
- `README.md` – Project documentation

## How to Run

### Backend

```bash
cd backend
python -m venv venv
```

On Windows:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe -m uvicorn main:app --reload
```

### Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser.

## Project Goal

To bridge the gap between software ideas and software development by converting natural-language descriptions into structured development plans.

## Current Prototype

Blueprint generation currently uses a rule-based template engine. AI integration is a planned enhancement.

---

**Developed for: Prompt Wars**

