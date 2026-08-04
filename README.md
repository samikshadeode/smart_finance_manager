# FiscalFlow - Smart Personal Finance Manager

## Overview

FiscalFlow is a smart personal finance manager designed not only to help users track their income and expenses but also to provide meaningful insights into their spending habits.

While exploring finance tracker ideas for CS50, I noticed that many applications focused mainly on recording transactions. However, I wanted to build a system that could help users understand their financial behaviour and improve their spending habits.

FiscalFlow goes beyond traditional CRUD-based finance applications by using data structures and algorithms to analyze financial patterns, detect irregularities, and provide personalized recommendations.

---

# Features

FiscalFlow allows users to:

- Record daily income and expenses
- Set financial goals
- Create separate savings funds for different goals
- Track savings progress using progress bars
- View transactions for a specific date or date range
- Detect unusual spending patterns
- Identify possible subscription leaks
- Find the most profitable financial periods
- Suggest optimal budget allocation across expense categories
- Alert users about sudden spikes in spending

---

# Tech Stack

## Backend
- Python
- Flask

## Database
- SQLite / SQL

## Frontend
- HTML
- CSS
- JavaScript
- Bootstrap

---

# Implementation

## User Authentication

- Implemented user registration and login functionality using Flask sessions.
- Used SQL to store and manage user credentials.
- Authentication logic was inspired by the CS50 Finance problem set.

---

## Dashboard Interface

- Created an interactive dashboard where users can access all financial features.
- Built the UI using HTML and Bootstrap components.
- Designed custom elements such as the logo using CSS.

---

# Database Usage

SQL is used for storing:

- User information
- Transaction history
- Savings goals and progress
- Budget allocations across categories

Users can retrieve:
- Transactions for a particular date
- Transactions between two dates
- Complete financial history

using SQL queries.

---

# Data Structures and Algorithms Used

FiscalFlow uses multiple algorithms and data structures to provide smart financial insights.

---

## Maximum Profit Streak - Kadane's Algorithm

### Purpose:
Find the most profitable financial period.

### Implementation:
- Created a hash map storing transaction dates and corresponding financial values.
- Income is represented as positive values.
- Expenses are represented as negative values.
- Transactions are sorted chronologically and stored in an array.
- Applied Kadane's Algorithm to find the maximum sum subarray.

### Benefit:
Efficiently identifies the time period with the highest net financial gain.

---

## Unusual Spending Detection - Sliding Window Algorithm

### Purpose:
Detect sudden increases in spending.

### Implementation:
- Weekly expenses are compared with the average expenses of previous weeks.
- A sliding window approach continuously updates weekly comparisons.

### Benefit:
Instead of repeatedly querying the database and recalculating weekly expenses, the sliding window technique reduces unnecessary computation and improves efficiency.

---

## Optimal Budget Allocation - Greedy Algorithm (Knapsack Approach)

### Purpose:
Help users distribute their budget efficiently across categories.

### Implementation:
- Users provide:
  - Total available budget
  - Importance factor for each expense category
- Calculated the budget-to-importance ratio for every category.
- Categories are sorted according to priority.
- Budget is allocated greedily until the available budget is exhausted.

### Benefit:
Provides an optimized budget distribution based on user priorities.

---

## Subscription Leak Detection - Hash Maps

### Purpose:
Identify recurring expenses that may represent unused subscriptions.

### Implementation:
- Created tuples containing:
  - Expense category
  - Amount spent
  - Day of transaction
- Stored these tuples as keys in a hash map.
- Counted repeated occurrences of similar transactions.
- Expenses occurring more than three times are flagged as possible subscription leaks.

### Benefit:
Helps users discover unnecessary recurring expenses.

---

## Highest Expense Tracking - Heap Data Structure

### Purpose:
Identify the largest expenses within a given period.

### Implementation:
- Used heap structure to efficiently maintain and retrieve high-value transactions.

### Benefit:
Allows quick identification of major spending areas.

---

# Motivation

FiscalFlow was built with the idea that financial management should not only answer:

"Where did my money go?"

but also:

"How can I improve my financial decisions?"

By combining finance tracking with algorithm-based analysis, FiscalFlow helps users make smarter budgeting decisions.

---

## Built As

CS50x Final Project
