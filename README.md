# Smart Expense Tracker – Expense Analysis & Visualization System

## 📌 Project Overview

The **Smart Expense Tracker** is a Python-based data analysis application designed to manage, analyze, filter, and visualize personal expenses using Pandas, NumPy, Matplotlib, and Seaborn.

This project allows users to maintain expense records, load expense data from CSV files, generate category-wise financial reports, calculate important spending metrics, and understand their spending patterns through different visualizations.

The application provides a menu-driven interface that makes expense management and data analysis simple and interactive.

## ✨ Key Features

### 1. Expense Logging
- Add new expenses with date, category, amount, and description.
- Store expense records in a Pandas DataFrame.
- Automatically update the expense dataset.

### 2. Data Loading and Cleaning
- Load expense records from CSV files.
- Convert date columns into datetime format.
- Display the first 20 records.
- Identify missing values in the dataset.

### 3. Analysis and Metrics
- Calculate total expenses.
- Calculate average expenses.
- Generate category-wise expense reports.
- Display total and average spending for each category.

### 4. Data Filtering
- Filter expenses using a date range.
- Filter expenses by category.
- Filter expenses by a specific amount.
- Display filtered records.

### 5. Data Visualization

Generate different visual representations of expense data:

- **Bar Chart:** Analyze expenses across different categories.
- **Line Chart:** Understand spending trends over time.
- **Pie Chart:** View proportional spending distribution by category.
- **Histogram:** Analyze the frequency distribution of expense amounts.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |

## 📂 Project Structure

```text
Smart-Expense-Tracker/
│
├── expenses.csv
├── Expense_Tracker.py
└── README.md
```

## 📊 Dataset Information

The project uses a CSV dataset named `expenses.csv` containing expense information.

| Column | Description |
|---|---|
| Date | Date of the expense (YYYY-MM-DD) |
| Category | Expense category |
| Amount | Expense amount in Indian Rupees (₹) |
| Description | Details about the expense |

**Sample Categories:**
- Food
- Transport
- Utilities
- Entertainment
- Shopping

## ⚙️ Installation and Setup

**1. Clone the Repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Navigate to the Project Folder**

```bash
cd Smart-Expense-Tracker
```

**3. Install Required Libraries**

```bash
pip install pandas numpy matplotlib seaborn
```

**4. Run the Application**

```bash
python Expense_Tracker.py
```

**5. Load the Dataset**

When prompted, enter the CSV file path:

```text
expenses.csv
```

## 🖥️ Main Menu

The application provides the following menu options:

```text
========== SMART EXPENSE TRACKER ==========

1. Expense Logging
2. Data Loading and Cleaning
3. Analysis and Metrics
4. Data Filtering
5. Data Visualization
6. Exit
```

## 🎯 Learning Outcomes

Through this project, I practiced and improved my understanding of:

- Python Object-Oriented Programming (OOP).
- Pandas DataFrames and data manipulation.
- Reading and analyzing CSV files.
- Data filtering and grouping operations.
- Statistical calculations using Pandas.
- Data visualization using Matplotlib and Seaborn.
- Exception handling and menu-driven programming.

## 👩‍💻 Author

**Vaidika Ghoghari**

- **GitHub:** [Visit My GitHub Profile](https://github.com/vaidika-ghoghari)
- **LinkedIn:** [Visit My LinkedIn Profile](https://www.linkedin.com/in/vaidika-ghoghari-2196a534a)
- **Email:** [Contact Me](mailto:ghogharivaidika@gmail.com)

---

⭐ If you find this project useful, feel free to explore and give it a star!
