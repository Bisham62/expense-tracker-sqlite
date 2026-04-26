# 💰 Expense Tracker with SQLite

## Project Overview
I built this project to better understand how everyday expenses can be tracked and analyzed in a simple system. Instead of just storing data, I wanted something that could actually show patterns in spending.

This is a command-line expense tracker that stores data using SQLite and provides basic insights like total spending, category breakdown, and monthly trends.

This project focuses on combining data storage with simple analysis to make the data more useful.

---

## Key Features
- Lets users add expenses (amount, category, date)
- Stores data in a SQLite database
- Displays all recorded expenses
- Calculates total spending
- Breaks down spending by category
- Shows monthly spending trends
- Highlights highest spending category and month

---

## Implementation Approach

### Data Storage
Set up a SQLite database to store expenses in a structured way.

### User Interaction
Built a simple command-line interface so users can easily add and view expenses.

### Data Analysis
Used Python logic to:
- group expenses by category  
- calculate monthly totals  
- identify patterns like highest spending areas  

I also standardized category inputs to avoid inconsistent data.

---

## Example Insight Output
```
---Insights---
Highest Spending Month: 2026-04 ($540.00)
Highest Spending Category: Food ($320.00)
```

---

## Skills & Learning
- Connecting Python with a database (SQLite)
- Writing and executing SQL queries
- Managing and organizing data
- Turning raw data into useful insights

---

## Current Limitations
- Runs only in the command line (no GUI yet)
- Data is entered manually
- No charts or visualizations

---

## Future Improvements
- Add a simple dashboard or visualization
- Export data to CSV for external use
- Add budgeting features or alerts

---

## Key Takeaway
This project helped me understand how data storage and analysis work together. It’s a simple system, but it shows how raw data can be turned into something useful.
