
import sqlite3
import sys
from pathlib import Path
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, flash

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "database" / "cyber_heist.db"

sys.path.insert(0, str(PROJECT_ROOT))

from backend.fraud_detector import detect_fraud

app = Flask(__name__)
app.secret_key = "cyber-heist-demo-key"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@app.route("/")
def dashboard():
    conn = get_db()

    accounts = conn.execute("""
        SELECT * FROM bank_accounts
        ORDER BY account_id
    """).fetchall()

    transfers = conn.execute("""
        SELECT * FROM bank_transfers
        ORDER BY transfer_id DESC
        LIMIT 10
    """).fetchall()

    total_balance = conn.execute(
        "SELECT COALESCE(SUM(balance), 0) FROM bank_accounts"
    ).fetchone()[0]

    total_transactions = conn.execute(
        "SELECT COUNT(*) FROM bank_transfers"
    ).fetchone()[0]

    successful_count = conn.execute("""
        SELECT COUNT(*) FROM bank_transfers
        WHERE status = 'Successful'
    """).fetchone()[0]

    blocked_count = conn.execute("""
        SELECT COUNT(*) FROM bank_transfers
        WHERE status = 'Blocked'
    """).fetchone()[0]

    conn.close()

    return render_template(
        "dashboard.html",
        accounts=accounts,
        transfers=transfers,
        total_balance=total_balance,
        total_transactions=total_transactions,
        successful_count=successful_count,
        blocked_count=blocked_count
    )


@app.route("/send-money", methods=["POST"])
def send_money():

    sender = request.form.get("sender_account", "").strip()
    receiver = request.form.get("receiver_account", "").strip()
    location = request.form.get("location", "").strip()

    try:
        amount = float(request.form.get("amount", 0))
    except (ValueError, TypeError):
        flash("Please enter a valid amount.", "danger")
        return redirect(url_for("dashboard"))

    # Input validation
    if not sender or not receiver or not location or amount <= 0:
        flash("Please enter all valid transaction details.", "danger")
        return redirect(url_for("dashboard"))

    if sender == receiver:
        flash("Sender and receiver accounts cannot be the same.", "danger")
        return redirect(url_for("dashboard"))

    conn = get_db()

    try:
        cursor = conn.cursor()

        # Verify accounts
        sender_account = cursor.execute("""
            SELECT * FROM bank_accounts
            WHERE account_id = ?
        """, (sender,)).fetchone()

        receiver_account = cursor.execute("""
            SELECT * FROM bank_accounts
            WHERE account_id = ?
        """, (receiver,)).fetchone()

        if not sender_account or not receiver_account:
            flash("Invalid sender or receiver account.", "danger")
            return redirect(url_for("dashboard"))

        if sender_account["balance"] < amount:
            flash("Insufficient account balance.", "danger")
            return redirect(url_for("dashboard"))

        # Prepare transaction
        now = datetime.now()

        transaction = {
            "amount_pkr": str(amount),
            "timestamp": now.strftime("%m/%d/%Y %H:%M"),
            "location": location
        }

        # Get sender's most recent transaction attempt
        previous_row = cursor.execute("""
            SELECT transfer_time, location
            FROM bank_transfers
            WHERE sender_account = ?
            ORDER BY transfer_id DESC
            LIMIT 1
        """, (sender,)).fetchone()

        previous_transaction = None

        if previous_row:
            previous_time = datetime.strptime(
                previous_row["transfer_time"],
                "%Y-%m-%d %H:%M:%S"
            )

            previous_transaction = {
                "timestamp": previous_time.strftime("%m/%d/%Y %H:%M"),
                "location": previous_row["location"] or "Online"
            }

        # Fraud detection
        result = detect_fraud(transaction, previous_transaction)

        risk_score = result["risk_score"]
        risk_level = result["risk_level"]
        reasons = result["detection_reasons"]

        # Block high-risk transactions (75 or above)
        if risk_score >= 75:

            cursor.execute("""
                INSERT INTO bank_transfers
                (sender_account, receiver_account, amount,
                 transfer_time, status, risk_score, location)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                sender,
                receiver,
                amount,
                now.strftime("%Y-%m-%d %H:%M:%S"),
                "Blocked",
                risk_score,
                location
            ))

            conn.commit()

            flash(
                f"Transaction BLOCKED! Risk: {risk_level} | "
                f"Score: {risk_score}/100 | Reasons: {reasons}",
                "danger"
            )

        else:
            # Transfer money only if allowed
            cursor.execute("""
                UPDATE bank_accounts
                SET balance = balance - ?
                WHERE account_id = ?
            """, (amount, sender))

            cursor.execute("""
                UPDATE bank_accounts
                SET balance = balance + ?
                WHERE account_id = ?
            """, (amount, receiver))

            cursor.execute("""
                INSERT INTO bank_transfers
                (sender_account, receiver_account, amount,
                 transfer_time, status, risk_score, location)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                sender,
                receiver,
                amount,
                now.strftime("%Y-%m-%d %H:%M:%S"),
                "Successful",
                risk_score,
                location
            ))

            conn.commit()

            flash(
                f"Transaction SUCCESSFUL! PKR {amount:,.2f} transferred. "
                f"Risk: {risk_level} | Score: {risk_score}/100",
                "success"
            )

    except Exception as error:
        conn.rollback()
        flash(f"Transaction error: {error}", "danger")

    finally:
        conn.close()

    return redirect(url_for("dashboard"))


if __name__ == "__main__":
    app.run(debug=True)
