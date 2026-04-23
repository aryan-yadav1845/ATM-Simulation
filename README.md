# ATM Simulation System 🏦

A robust Python command-line application that simulates the core functionalities of an Automated Teller Machine (ATM). This project focuses on state management, user input validation, and transaction logging.

## ✨ Features
- **Real-time Balance:** Check your current account balance at any time.
- **Secure Deposits:** Add funds to your account with immediate balance updates.
- **Smart Withdrawals:** Withdraw money with built-in checks to prevent overdrafts (insufficient funds).
- **Mini-Statement:** A detailed transaction history that records:
  - Date and Time of transaction.
  - Transaction Type (Deposit/Withdrawal).
  - Amount processed.
  - Final balance after the transaction.
- **Error Handling:** Protects the system from crashing if the user enters non-numeric data.

## 🛠️ Technical Implementation
- **Dictionaries & Lists:** Transaction history is stored as a list of dictionaries for organized data retrieval.
- **Global State:** Manages account balance across multiple function scopes.
- **Datetime Integration:** Uses Python's `datetime` module to provide accurate timestamps for every transaction.
- **Input Sanitization:** Uses `try-except` blocks to handle invalid user inputs safely.

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone [https://github.com/aryan-yadav1845/ATM-Simulation.git](https://github.com/aryan-yadav1845/ATM-Simulation.git)
