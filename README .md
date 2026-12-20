# Personal Expense Tracker with CSV

## About the Project
The Personal Expense Tracker is a beginner-friendly Python application that helps users record and manage their daily expenses.

It uses CSV file handling to store expense details permanently.

## Features
- Add new expenses.
- View all recorded expenses.
- Filter expenses by category.
- Filter expenses by month.
- Calculate total spending for each category.
- Display grand total expenses.
- Find the biggest single expense.
- Automatically create the CSV file if missing.

## Technologies Used
- Python 3
- CSV Module
- Datetime Module

## Project Files
- `main.py` – Main Python program.
- `expenses.csv` – Stores expense records.

## How to Run
1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the following command:

```bash
python main.py
```

5. Select an option from the menu.

## CSV Format

| Date | Category | Description | Amount |
|---|---|---|---|
| 2026-10-01 | Food | Lunch | 120.50 |
| 2026-10-03 | Travel | Bus fare | 40.00 |

## Problem Fixed
Initially, expense records could be lost when the program was closed. This was solved by using CSV file handling to store expenses permanently and retrieve them whenever the program runs.

## Project Information
InternCircle – Python Programming  
Project 03: Personal Expense Tracker with CSV