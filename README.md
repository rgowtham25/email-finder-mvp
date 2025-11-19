# RoleFinder — Email Finder MVP

RoleFinder is a minimal Python Flask project (MVP) that lets users search for professional emails by role and company. It provides a simple web UI to enter company, role, and position (e.g., "Manager") and displays guessed or found email addresses. The app uses Hunter.io's Email Finder API when an API key is supplied; otherwise, it falls back to a deterministic mock email for demo/testing.

---

## 🚀 Features

- Clean Bootstrap-based UI for quick lookups
- Backend API endpoint `/api/emails` for programmatic use
- Uses Hunter.io Email Finder API (if `HUNTER_API_KEY` is provided) to locate emails
- Mock/deterministic email fallback when no API key is set (for local testing)
- Copy-to-clipboard support in the UI

---

## 🧭 Project Structure

```
email-finder-mvp/
├─ app.py                 # Flask app and backend logic
├─ requirements.txt       # Python dependencies
├─ .env                   # Environment variables (should be created by user)
├─ templates/
│  └─ index.html          # UI: search form and results rendering
└─ static/
   └─ style.css           # Optional styling
```

---

## ⚙️ Requirements

- Python 3.9+ (works with 3.10/3.11)
- Windows, Linux or macOS — the repo uses Flask and simple HTTP calls
- A (optional) Hunter.io API key for real email lookups

Required Python packages are listed in `requirements.txt`:

- flask==2.3.3
- requests==2.31.0
- python-dotenv==1.0.0

---

## 🔧 Setup & Installation

1. Clone the repo (or copy files):

```powershell
# Windows PowerShell
git clone https://your-repo-url.git
cd email-finder-mvp
```

2. Create and activate a virtual environment (recommended):

```powershell
python -m venv venv
# In PowerShell
venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Create `.env` with your Hunter API (optional):

```
# .env file
HUNTER_API_KEY=your_hunter_api_key_here
```

If you do not add `HUNTER_API_KEY`, the app will run but will return a fallback deterministic email address (e.g., `john.smith@google.com`) for demo/testing.

5. Run the app:

```powershell
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

---

## 🧩 How It Works

- The UI posts a JSON payload with `company`, `role`, and `person` to `/api/emails`.
- `search_people_by_role` function (in `app.py`) generates a short list of mock people (for MVP/demo) and fetches emails via `find_email` for each name.
- `find_email` calls Hunter.io Email Finder API when `HUNTER_API_KEY` is present. If not present or if the API fails, it returns a deterministic `first.last@{company}.com` email as a fallback.

Notes:
- The People search is a mock for this MVP — a production-ready system would query a people search API or an internal database.
- The Hunter API response is printed to console for debugging.

---

## 🧪 API Documentation

- POST /api/emails
  - Content-Type: application/json
  - Body:
    - `company` (string) — e.g. `google`
    - `role` (string) — e.g. `data scientist`
    - `person` (string) — e.g. `manager`
  - Success response: 200
    - { success: true, results: [ {name, title, email, confidence} ], search_criteria }
  - Error responses:
    - 400 if any field is empty
    - 404 if no matches were found

Example `curl` (PowerShell compatible):

```powershell
curl -Uri "http://127.0.0.1:5000/api/emails" -Method POST -Body (ConvertTo-Json @{company = 'google'; role = 'data scientist'; person = 'manager'}) -ContentType "application/json"
```

---

## ✅ UI Behavior

- The search form sends the POST request to `/api/emails` and displays results in a table.
- Results show name, inferred title (a combination of `person` and `role`), email, and confidence badge.
- You can copy discovered email addresses via the copy button in the UI.

---

## 🔒 Security & Privacy

- Ensure you are using the Hunter API key responsibly and comply with Hunter.io terms.
- Do not commit `.env` or secret keys to source control.
- This project uses deterministic fallback emails for demonstration — do not treat those addresses as genuine.

---

## ▶️ Running in Production

For production, consider:

- Using a real people search / contact discovery service instead of the mock list
- Using a production WSGI server such as Gunicorn (Linux) or waitress (Windows)
- Putting behind an HTTPS reverse proxy and rate-limiting to protect the API key
- Adding tests and logging

An example command to run with `waitress` on Windows after installing the package:

```powershell
pip install waitress
waitress-serve --listen=*:5000 app:app
```

---

## ♻️ Contributing

- Create an issue describing your enhancement or bug.
- Submit a PR for non-breaking changes and be sure to add tests where appropriate.

---

## 🔬 Future improvements

- Replace mock people list with real People Search API integration
- Rate limiting and caching of results
- Add user-facing success/error analytics
- Add unit tests for `search_people_by_role` and `find_email`

---

## 🧾 License

This project is provided as-is for demonstration purposes. If you'd like, add a proper license (MIT, Apache-2.0, etc.).

---

## 👥 Author and Credits

This is a simple MVP/demo. The UI was built with Bootstrap (CDN) and the app integrates Hunter.io via `requests` when available.

---

If you want, I can also add a `README.md` badge for CI/coverage and create `Procfile` or `Dockerfile` to help deployment — tell me which you'd prefer next.
