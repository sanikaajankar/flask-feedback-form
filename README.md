# Flask Feedback Form with Server-Side Validation

A web application built with Python and Flask that collects user feedback, validates required fields and email format on the server side, and displays clear success or error messages.

## Features
- **Server-Side Validation**: Checks that `name`, `email`, and `message` are non-empty, enforces valid email syntax via regex, and checks field length bounds.
- **User Feedback Alerts**: Uses Flask `flash()` messages to display styled Bootstrap success and error banners while preserving user input on validation failure.
- **Security Best Practices**: Generates `SECRET_KEY` dynamically from environment variables without hard-coded secrets.

## How to Run Locally
1. Install dependencies: `pip install -r requirements.txt`
2. Start the server: `python app.py`
3. Open `http://localhost:5000/` in your browser.
