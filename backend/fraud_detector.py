
from datetime import datetime


def detect_fraud(transaction, previous_transaction=None):
    risk_score = 0
    detection_reasons = []

    amount = float(transaction["amount_pkr"])

    # Rule 1: Unusual transaction amount
    if amount >= 60000:
        risk_score += 25
        detection_reasons.append("Unusual Amount")

    if previous_transaction is not None:

        current_time = datetime.strptime(
            transaction["timestamp"], "%m/%d/%Y %H:%M"
        )

        previous_time = datetime.strptime(
            previous_transaction["timestamp"], "%m/%d/%Y %H:%M"
        )

        time_gap = (
            current_time - previous_time
        ).total_seconds() / 60

        # Rule 2: Rapid transactions
        if 0 < time_gap <= 2:
            risk_score += 25
            detection_reasons.append("Rapid Transactions")

        # Rule 3: Location change
        current_location = transaction["location"].strip().lower()
        previous_location = previous_transaction["location"].strip().lower()

        if current_location != previous_location:
            risk_score += 25
            detection_reasons.append("Location Change")

    # Risk classification
    if risk_score >= 75:
        risk_level = "High"
    elif risk_score >= 50:
        risk_level = "Medium"
    elif risk_score >= 25:
        risk_level = "Low"
    else:
        risk_level = "Low"

    # Final decision
    if risk_score >= 75:
        final_decision = "Block transaction and generate alert"
    else:
        final_decision = "Allow"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "detection_reasons": "; ".join(detection_reasons),
        "final_decision": final_decision
    }
