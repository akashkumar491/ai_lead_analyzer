from urllib.parse import urlparse


def validate_lead_input(data: dict) -> list[str]:
    errors = []

    if not data.get("company", "").strip():
        errors.append("Company name is required.")

    if not data.get("website", "").strip():
        errors.append("Website URL is required.")
    else:
        url = data["website"].strip()
        parsed = urlparse(url)
        if parsed.scheme not in ("http", "https"):
            errors.append("Website must be a valid HTTP/HTTPS URL.")
        elif not parsed.netloc:
            errors.append("Website must be a valid HTTP/HTTPS URL.")

    if not data.get("service", "").strip():
        errors.append("Service required is required.")

    if not data.get("budget", "").strip():
        errors.append("Budget is required.")

    if not data.get("goal", "").strip():
        errors.append("Business goal is required.")

    return errors
