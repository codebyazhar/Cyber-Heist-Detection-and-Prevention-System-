# 🛡️ Cyber Heist Detection and Prevention System

### A Rule-Based Banking Fraud Detection and Prevention System

##  Project Overview

The **Cyber Heist Detection and Prevention System** is a Python-based security project designed to identify and prevent suspicious banking transactions through a rule-based fraud detection mechanism.

The system simulates a secure banking environment where users can transfer money between demo bank accounts. Each transaction is analyzed using multiple security parameters, including transaction amount, transaction timing, and geographical location.

Based on the calculated risk score, the system automatically decides whether a transaction should be allowed or blocked.

This project demonstrates how automated fraud detection techniques can help improve transaction security and reduce the risk of unauthorized financial activities.

> **Note:** This is an educational banking simulation. It uses demo accounts and synthetic transaction data, not real banking services or customer information.

##  Project Objectives

- Detect suspicious banking transactions.
- Calculate transaction risk scores.
- Prevent potentially fraudulent transactions.
- Simulate secure money transfers between bank accounts.
- Maintain transaction records in a database.
- Provide a dashboard for transaction monitoring.

##  Key Features

- **Fraud Detection:** Identifies suspicious transactions using predefined security rules.
- **Risk Scoring:** Assigns risk scores based on detected suspicious activities.
- **Automatic Transaction Blocking:** Blocks transactions that reach the high-risk threshold.
- **Banking Simulation:** Supports money transfers between demo bank accounts.
- **Location Monitoring:** Checks geographical location changes.
- **Transaction Monitoring:** Maintains transaction history and security status.
- **Interactive Dashboard:** Displays banking activity and transaction information.
- **Database Integration:** Stores account and transaction records using SQLite.

##  How the System Works

1. A user initiates a money transfer between two demo bank accounts.
2. The system collects transaction details, including amount, timestamp, and location.
3. The fraud detection engine analyzes the transaction.
4. Security rules generate a risk score.
5. The system evaluates the final risk level.
6. High-risk transactions are blocked, while eligible transactions are processed.
7. Transaction details are stored and displayed on the dashboard.

##  Fraud Detection Mechanism

The system uses three primary detection rules:

| Detection Rule | Risk Score |
|---|---:|
| Unusually high transaction amount (PKR 60,000 or above) | +25 |
| Rapid transaction within 2 minutes | +25 |
| Change in transaction location | +25 |

### Risk-Based Decision

| Risk Score | Risk Level | Decision |
|---|---|---|
| 0–25 | Low | Allow |
| 50 | Medium | Allow |
| 75 or above | High | Block |

##  Dashboard Screenshots

Screenshots of the banking dashboard and transaction monitoring interface will be added here.

### 1. Main Dashboard
![Main Dashboard](screenshots/dashboard.png)

### 2. Money Transfer Interface
![Money Transfer](screenshots/money-transfer.png)

### 3. Transaction Monitoring
![Transaction Monitoring](screenshots/transactions.png)

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Web Framework:** Flask
- **Database:** SQLite
- **Frontend:** HTML, CSS
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub

##  Project Structure

```text
Cyber-Heist-Detection-and-Prevention-System/
│
├── backend/
│   ├── database.py
│   ├── fraud_detector.py
│   └── transaction_handler.py
│
├── dashboard/
│   ├── app.py
│   ├── static/
│   └── templates/
│
├── data/
│   ├── transactions_4000.csv
│   └── expected_results_4000.csv
│
├── setup_bank.py
├── add_location.py
├── main.py
├── validation.py
├── process_transactions.py
├── requirements.txt
└── README.md
```

##  Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/codebyazhar/Cyber-Heist-Detection-and-Prevention-System-.git
```

### 2. Navigate to the Project Directory

```bash
cd Cyber-Heist-Detection-and-Prevention-System-
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the Demo Banking Database

```bash
python setup_bank.py
python add_location.py
```

### 5. Run the Application

```bash
python -m dashboard.app
```

### 6. Open the Dashboard

Visit:

```text
http://127.0.0.1:5000
```

## Testing

The project includes testing scripts for:

- Transaction validation.
- Fraud detection rules.
- Risk score calculation.
- Transaction processing.

Run the tests using:

```bash
python -m unittest discover -s . -p "test_*.py"
```

##  Limitations

- The system uses predefined rule-based detection rather than a trained machine learning model.
- Banking operations are simulated using demo accounts.
- The project is intended for educational and demonstration purposes.
- It is not connected to real banking infrastructure.

##  Project Information

**Project Name:** Cyber Heist Detection and Prevention System

**Project Type:** Academic / Information Security Project

**Developed By:** Azhar Mehmood and Habiba

**Programming Language:** Python

**University:** University of Sargodha

##  Future Improvements

- Introduce machine learning-based fraud detection.
- Add user authentication and role-based access.
- Improve transaction analytics and reporting.
- Integrate advanced security monitoring features.

---
