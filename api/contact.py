"""Small serverless endpoint for the static portfolio's contact form."""
import html
import json
import os
import urllib.error
import urllib.request

from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 20 * 1024

CONTACT_EMAIL = "techwithpraisejames@gmail.com"


@app.post("/api/contact")
def submit_contact():
    api_key = os.environ.get("RESEND_API_KEY", "").strip()
    from_email = os.environ.get("RESEND_FROM_EMAIL", "").strip()
    if not api_key or not from_email:
        return jsonify({"error": "Direct submission is temporarily unavailable."}), 503

    data = request.get_json(silent=True) or {}
    if data.get("website_check"):
        return jsonify({"ok": True})

    fields = {
        key: str(data.get(key, "")).strip()[:limit]
        for key, limit in {
            "name": 120,
            "email": 254,
            "company": 160,
            "website": 500,
            "need": 160,
            "timeline": 160,
            "budget": 160,
            "details": 5000,
        }.items()
    }
    if not fields["name"] or "@" not in fields["email"]:
        return jsonify({"error": "Please add a valid name and email."}), 400

    subject = f"Portfolio inquiry from {fields['name']}"
    body = "\n".join(
        [
            f"Name: {fields['name']}",
            f"Email: {fields['email']}",
            f"Company: {fields['company']}",
            f"Website: {fields['website']}",
            f"What they need: {fields['need']}",
            f"Timeline: {fields['timeline']}",
            f"Budget range: {fields['budget']}",
            "",
            "Project:",
            fields["details"],
        ]
    )
    payload = json.dumps(
        {
            "from": from_email,
            "to": [CONTACT_EMAIL],
            "reply_to": fields["email"],
            "subject": subject,
            "text": body,
            "html": (
                '<pre style="font:16px/1.5 system-ui;white-space:pre-wrap">'
                f"{html.escape(body)}</pre>"
            ),
        }
    ).encode("utf-8")
    resend_request = urllib.request.Request(
        "https://api.resend.com/emails",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(resend_request, timeout=10) as response:
            if response.status >= 300:
                raise urllib.error.HTTPError(
                    response.url,
                    response.status,
                    "Send failed",
                    response.headers,
                    None,
                )
    except (urllib.error.URLError, TimeoutError):
        return jsonify(
            {"error": "Your message could not be sent. Please use Email directly."}
        ), 502
    return jsonify({"ok": True})
