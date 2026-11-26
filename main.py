import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class ExpenseTracker:
    def __init__(self):
        self.expenses = pd.DataFrame(columns=['Date', 'Category', 'Amount', 'Description'])

    def load_expenses(self, file_path):
        self.expenses = pd.read_csv(file_path, parse_dates=['Date'])
        
        
       

    def add_expense(self, date, category, amount, description):
        new_expense = pd.DataFrame([[date, category, amount, description]],
                                    columns=['Date', 'Category', 'Amount', 'Description'])
        self.expenses = pd.concat([self.expenses, new_expense], ignore_index=True)

    def get_summary(self):
        total_expenses = self.expenses['Amount'].sum()
        average_expense = self.expenses['Amount'].mean()
        return {
            'Total Expenses': total_expenses,
            'Average Expense': average_expense
        }

    def filter_expenses(self, start_date=None, end_date=None, category=None):
        print("\n==== Filtering expenses ====")
        filtered_expenses = self.expenses
        if start_date:
            filtered_expenses = filtered_expenses[filtered_expenses['Date'] >= start_date]
        if end_date:
            filtered_expenses = filtered_expenses[filtered_expenses['Date'] <= end_date]
        if category:
            filtered_expenses = filtered_expenses[filtered_expenses['Category'] == category]
        return filtered_expenses

    def generate_report(self):
        summary = self.get_summary()
        print("\n==== Expense Summary ====")
        
        for category, group in self.expenses.groupby('Category'):
            category_total = group['Amount'].sum()
            category_average = group['Amount'].mean()
            print(f"\nCategory: {category}")
            print("-" * 30)
            print(f"Total Expenses: ₹{category_total:.2f}")
            print(f"Average Expense: ₹{category_average:.2f}")

        print(f"Total Expenses: ${summary['Total Expenses']:.2f}")
        print(f"Average Expense: ${summary['Average Expense']:.2f}")
        

    def visualize_data(self):
        try:
            print("\n==== Visualizing data ====")
            if self.expenses.empty:
                print("No expenses to visualize.")
                return

            print("\nEnter choice for visualization:")
            print("1. Total Expenses by Category(Bar Chart)")
            print("2. Spending trends Over Time(Line Chart)")
            print("3. Proportional Spending Distribution by Category(Pie Chart)")
            print("4. Frequency of Expenses by Amount(Histogram)")

            choice = int(input("Enter your choice: "))
            if choice == 1:

                plt.figure(figsize=(10, 6))
                sns.barplot(x='Category', y='Amount', data=self.expenses, color = 'purple')
                plt.title('Total Expenses by Category')
                
                plt.xlabel('Category')
                plt.ylabel('Total Amount')
                plt.xticks(rotation=45)
                plt.tight_layout()
                plt.show()

            elif choice == 2:
                plt.figure(figsize=(10, 6))
                self.expenses['Date'] = pd.to_datetime(self.expenses['Date'])
                daily_expenses = self.expenses.groupby('Date')['Amount'].sum().reset_index()
                sns.lineplot(x='Date', y='Amount', data=daily_expenses, color='orange')
                plt.title('Spending Trends Over Time')
                plt.xlabel('Date')
                plt.ylabel('Total Amount')
                plt.tight_layout()
                plt.show()

            elif choice == 3:
                plt.figure(figsize=(8, 8))
                category_totals = self.expenses.groupby('Category')['Amount'].sum()
                category_totals.plot.pie(autopct='%1.1f%%', startangle=90, colors =['red', 'orange', 'yellow', 'blue', 'purple'])
                plt.title('Proportional Spending Distribution by Category')
                plt.legend(title='Category', bbox_to_anchor=(1.01 , 1), loc='upper left')
                plt.ylabel('')
                plt.tight_layout()
                plt.show()

            elif choice == 4:
                plt.figure(figsize=(10, 6))
                sns.histplot(self.expenses['Amount'], color='purple')
                plt.title('Frequency of Expenses by Amount')
                plt.legend(title='Category', bbox_to_anchor=(1.01 , 1), loc='upper left')
                plt.xlabel('Amount')
                plt.ylabel('Frequency')
                plt.tight_layout()
                plt.show()

        except Exception as e:
            print(f"An error occurred while visualizing data: {e}")
        except ValueError:
            print("Invalid input. Please enter a valid number.")

        
obj = ExpenseTracker()

while True:
    try:
        print("\n" + "=="*15)
        print("   Smart Expense Tracker Tracker   ")
        print("=="*15)
        print("1. Expense Logging")
        print("2. Data loading and Cleaning")
        print("3. Analysis and Metrics")
        print("4. Data Filtering")
        print("5. Data Visualization")
        print("6. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            try:
                print("\n==== Expense Logging ====")
                date = input("Enter date (YYYY-MM-DD): ")
                category = input("Enter category: ")
                amount = float(input("Enter amount: "))
                description = input("Enter description: ")
                obj.add_expense(date, category, amount, description)
                print("Expense added successfully.")
            except ValueError:
                print("Invalid input. Please enter a valid input in the correct format.")

        elif choice == 2:
            try:
                print("\n==== Loading and Cleaning Data ====")
                file_path = input("Enter the path to the CSV file: ")
                obj.load_expenses(file_path)
                print(obj.expenses.head(20))
                print("\nExpenses loaded successfully.")
                print("\nMissing Values :")
                print(obj.expenses.isnull().sum())
            except FileNotFoundError:
                print("File not found. Please check the file path and try again.")
            except Exception as e:
                print(f"An error occurred while loading expenses: {e}")

        elif choice == 3:
                    try:
                        obj.generate_report()
                    except Exception as e:
                        print(f"An error occurred while generating the report: {e}")
        

        elif choice == 4:
            while True:
                print("Enter the cloumn name :")
                print("1. Filter by Date")
                print("2. Filter by Category")  
                print("3. Filter by Amount")
                print("4. back to main menu")

                ch = int(input("Enter your choice: "))
                if ch == 1:
                    try:
                        start_date = input("Enter start date (YYYY-MM-DD): ")
                        end_date = input("Enter end date (YYYY-MM-DD): ")
                        filtered_expenses = obj.filter_expenses(start_date, end_date)
                        print(filtered_expenses)
                    except ValueError:
                        print("Invalid date format. Please use YYYY-MM-DD.")


                elif ch == 2:
                    try:
                        category = input("Enter category: ")
                        filtered_expenses = obj.filter_expenses(category=category)
                        print(filtered_expenses)
                    except Exception as e:
                        print(f"An error occurred while filtering by category: {e}")

                elif ch == 3:
                    try:
                        amount = float(input("Enter amount: "))
                        filtered_expenses = obj.expenses[obj.expenses['Amount'] == amount]
                        print(filtered_expenses)
                    except ValueError:
                        print("Invalid amount. Please enter a valid number.")

                elif ch == 4:
                    print("Returning to main menu...")
                    continue


        
        elif choice == 5:
            try:
                obj.visualize_data()
            except Exception as e:
                print(f"An error occurred while visualizing data: {e}")

        elif choice == 6:
            print("Exiting the application. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

    except Exception as e:
        print(f"An error occurred: {e}")
    except ValueError:
        print("Invalid input. Please enter a valid number.")
   