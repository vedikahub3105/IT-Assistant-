# ITAssist

ITAssist is a role-based, AI-powered internal IT helpdesk application. It includes an employee chat, RAG document ingestion, ticket escalation and tracking, an agent queue, and an administrator dashboard.

## Stack

- Streamlit frontend
- FastAPI REST API
- SQLite application database
- ChromaDB local vector store
- PyMuPDF PDF extraction
- Gemini API integration with a safe local fallback
- LangGraph-compatible controlled workflow services
- pytest API tests

## Local setup

1. Create and activate the virtual environment:

   ```powers
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. Copy the example environment file:

   ```powers
   Copy-Item .env.example .env
   ```

3. Optionally set `GEMINI_API_KEY` in `.env`. Without a key, ITAssist uses a built-in fallback response service.

4. Start the API:

   ```powers
   python run_api.py
   ```

5. In another terminal, start Streamlit:

   ```powers
   .\.venv\Scripts\python.exe -m streamlit run frontend/app.py
   ```

Open `http://localhost:8501`.

The polished public landing page is available at `http://localhost:8501/landing`. From the landing page,
the dashboard and sign-in actions return to the existing authenticated application at
`http://localhost:8501/`.

Authentication routes:

- Sign in: `http://localhost:8501/login`
- Create account: `http://localhost:8501/signup`
- One-click demo: `http://localhost:8501/demo`
- New accounts use the Employee role and can sign in with the email and password used during registration.
- Relative SQLite and ChromaDB paths are resolved from the project directory so starting the API from a different current folder does not create another local database.

## Demo accounts

| Role | Email | Password |
|---|---|---|
| Employee | `employee@itassist.local` | `employee123` |
| Agent | `agent@itassist.local` | `agent123` |
| Administrator | `admin@itassist.local` | `admin123` |

## Tests

```powers
.\.venv\Scripts\python.exe -m pytest -q
```

## API

The interactive API documentation is available at `http://127.0.0.1:8000/docs` while the backend is running.

## Security notes

- API keys belong in `.env` or a secrets manager and must not be committed.
- The JWT secret and database should be changed or replaced for deployment.
- Password reset and production identity-provider integration can be added behind the existing auth boundary.
- Uploaded documents are restricted to PDF files and the configured maximum size.
