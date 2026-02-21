# Phish-Train (Consent-Based Training)

  A minimal, ethical phishing-awareness training portal.

  ## What it does
  - Generates unique, per-user training links
  - Records click events (UTC timestamp, IP, user agent)
  - Shows a brief, serious debrief page
  - Provides a token-protected admin view for recent clicks

  ## What it does NOT do
  - No credential collection
  - No device access or intrusion
  - No stealth tracking beyond the explicit link click

  ## Quick start (local)
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
  export ADMIN_TOKEN='change-this'
  uvicorn app.main:app --host 0.0.0.0 --port 8000

  ## Generate links

  Create a users.csv with a label column:

  label
  Alice Smith
  Bob Jones

  Then:

  python3 scripts/generate_links.py http://YOUR_HOST:8000 users.csv

  ## Admin page

  http://YOUR_HOST:8000/admin?token=YOUR_ADMIN_TOKEN

  ## Export clicks

  python3 scripts/export_clicks.py

 ```
  # Ethical use

  This tool is intended for explicit, opt-in security awareness training only.


  If you want a more polished README with screenshots or deployment instructions, tell me
  where you plan to host.

 
