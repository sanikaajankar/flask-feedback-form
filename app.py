import os
import re
import secrets
from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY') or secrets.token_hex(32)

EMAIL_REGEX = re.compile(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$')


def validate_feedback(name, email, message):
    """Validate feedback form fields on the server and return a list of error messages."""
    errors = []
    if not name:
        errors.append("Name is required.")
    elif len(name) > 100:
        errors.append("Name must be 100 characters or fewer.")

    if not email:
        errors.append("Email address is required.")
    elif not EMAIL_REGEX.match(email):
        errors.append("Please enter a valid email address (e.g., user@example.com).")

    if not message:
        errors.append("Feedback message is required.")
    elif len(message) < 10:
        errors.append("Feedback message must be at least 10 characters long.")

    return errors


@app.route('/', methods=['GET', 'POST'])
def feedback():
    """Render the feedback form and handle server-side validation on submission."""
    form_data = {"name": "", "email": "", "message": ""}

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip()
        message = request.form.get('message', '').strip()
        form_data = {"name": name, "email": email, "message": message}

        errors = validate_feedback(name, email, message)
        if errors:
            for err in errors:
                flash(err, 'error')
            return render_template('feedback.html', form_data=form_data), 400

        flash(f"Thank you, {name}! Your feedback has been submitted successfully.", 'success')
        return redirect(url_for('feedback'))

    return render_template('feedback.html', form_data=form_data), 200


if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_DEBUG', '0') == '1')
