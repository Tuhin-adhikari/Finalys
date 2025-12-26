# Personal Expense Analyzer (Python)

A simple and personalized Python-based expense tracking and analysis system.  
This project helps you record daily expenses, analyze spending patterns, and visualize where your money goes.

---

## 📁 Project Structure

finalys/
│
├── main.py          # Entry point of the application
├── data.py          # Handles CSV loading and data parsing
├── analysis.py      # Performs calculations and insights
├── plots.py         # Generates graphs and visualizations
├── statements.csv   # Expense/income data
└── README.md        # Project documentation

---

## 📊 CSV File Format (statements.csv)

Your `statements.csv` **must** have the following headers (no extra spaces):

```csv
date,type,amount,category,base_budget,note
