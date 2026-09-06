import json
from pathlib import Path


# Find the project root folder
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def load_json(filename):
    """Load a JSON file from the data folder."""
    file_path = DATA_DIR / filename

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def get_customer_data(customer_id):
    """Retrieve customer information using the customer ID."""
    customers = load_json("customers.json")

    for customer in customers:
        if customer["customer_id"] == customer_id:
            return customer

    return None


def check_billing_records(customer_id):
    """Retrieve billing information for a customer."""
    billing_records = load_json("billing.json")

    customer_records = [
        record
        for record in billing_records
        if record["customer_id"] == customer_id
    ]

    return customer_records


def check_system_status():
    """Retrieve the current system status."""
    return load_json("system_status.json")


def calculate_severity(
    issue_type,
    urgency,
    billing_analysis=None,
    technical_analysis=None,
    customer_data=None,
    system_status=None,
):
    """
    Deterministically calculate case severity.

    HIGH:
    - Critical urgency
    - Account compromise/security issue
    - Critical system outage

    MEDIUM:
    - Billing/refund problems
    - Duplicate charges
    - Normal account/login problems

    LOW:
    - General questions
    - Missing information
    - Minor issues
    """

    issue_type = str(issue_type).lower()
    urgency = str(urgency).lower()

    billing_text = str(billing_analysis or "").lower()
    technical_text = str(technical_analysis or "").lower()
    system_text = str(system_status or "").lower()

    # HIGH severity rules
    if urgency == "high":
        return "HIGH"

    if any(
        keyword in technical_text
        for keyword in [
            "security breach",
            "account compromised",
            "hacked",
            "critical outage",
        ]
    ):
        return "HIGH"

    if "down" in system_text or "outage" in system_text:
        return "HIGH"

    # MEDIUM severity rules
    if issue_type in ["billing", "payment"]:
        return "MEDIUM"

    if any(
        keyword in billing_text
        for keyword in [
            "duplicate",
            "refund",
            "payment failed",
            "charged twice",
        ]
    ):
        return "MEDIUM"

    if issue_type in ["technical", "account access", "account"]:
        return "MEDIUM"

    # LOW severity
    return "LOW"