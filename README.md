Personal Expense Tracker

Project Overview

Personal Expense Tracker is a terminal-based application developed using Python and SQLite. It helps users record, manage, and analyze their daily expenses efficiently. The system stores expense details in a database and provides features such as category-based search, date range filtering, monthly summaries, budget tracking, and report generation.

Features

- Add Expense
- View All Expenses
- Search Expenses by Category
- Search Expenses by Date Range
- Monthly Spending Summary
- Budget Tracking
- Export Expense Report
- Delete Expense Records
- SQLite Database Storage
- Menu-Driven User Interface

Technologies Used

- Python
- SQLite
- SQL Queries
- Terminal-Based Interface

Database Schema

Table: expenses

Column Name| Data Type
id| INTEGER PRIMARY KEY AUTOINCREMENT
date| TEXT
category| TEXT
amount| REAL
description| TEXT

SQL Concepts Used

- INSERT
- SELECT
- DELETE
- SUM()
- AVG()
- ORDER BY
- BETWEEN
- WHERE Clause

Setup Instructions

1. Install Python on your system.
2. Download or clone the project.
3. Open the project folder in VS Code.
4. Open Terminal.
5. Run the following command:

python main.py

Execution Instructions

1. Launch the application.
2. Select a menu option.
3. Enter expense details when prompted.
4. View summaries, search records, track budget, and export reports.
5. Exit the application using the Exit option.

Project Structure

Expense_Tracker/

├── main.py

├── expense.db

├── report.txt

└── README.md

Sample Categories

- Food
- Transport
- Utilities
- Entertainment

Learning Outcomes

- Database Management using SQLite
- SQL Query Execution
- Expense Data Analysis
- Budget Monitoring
- File Handling
- Python Programming

Future Enhancements

- Graphical Reports
- User Authentication
- Monthly Budget Settings
- CSV Export Support
- Expense Charts and Visualizations

BY
 SAILAJA