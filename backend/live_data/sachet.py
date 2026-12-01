import requests

SACHET_URL = "https://sachet.ndma.gov.in/cap_public_website/FetchAllAlertDetails"


def get_sachet_alerts():
    response = requests.get(SACHET_URL, timeout=15)
    response.raise_for_status()

    data = response.json()

    alerts = []

    for alert in data:
        alerts.append({
            "id": alert.get("identifier"),
            "severity": alert.get("severity"),
            "severity_level": alert.get("severity_level"),
            "disaster_type": alert.get("disaster_type"),
            "area": alert.get("area_description"),
            "warning": alert.get("warning_message"),
            "start_time": alert.get("effective_start_time"),
            "end_time": alert.get("effective_end_time"),
            "source": alert.get("alert_source"),
            "centroid": alert.get("centroid"),
            "severity_color": alert.get("severity_color")
        })

    return alerts