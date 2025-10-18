import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import datetime 

# Budget Monitoring Application
class BudgetMonitor:
    # Initialize budget monitor
    def __init__(self, monthly_budget=0):
        self.budget_data = pd.DataFrame(columns=['Category', 'Amount', 'Date', 'Description'])
        self.monthly_budget = monthly_budget  # Fixed: use the parameter value
        self.categories = ['Food', 'Transport', 'Entertainment', 'Utilities', 'Others']

    # Add expense entry
    def add_expense(self, category, amount, description='', date=None):
        if date is None:
            date = pd.Timestamp.now()
        if category not in self.categories:
            print(f"Category '{category}' not recognized. Adding to 'Others'.")
            category = 'Others'
        new_expense = pd.DataFrame({'Category': [category], 'Amount': [amount], 'Date': [date], 'Description': [description]})
        self.budget_data = pd.concat([self.budget_data, new_expense], ignore_index=True)

    # Calculate total expenses
    def total_expenses(self):
        return self.budget_data['Amount'].sum()
    
    # Plot expenses by category
    def plot_expenses(self, chart_type='bar'):
        if self.budget_data.empty:
            print("No expenses to plot.")
            return
        
        expense_summary = self.budget_data.groupby('Category')['Amount'].sum().reset_index()

        plt.figure(figsize=(10, 6))
        
        if chart_type == 'pie':
            # Pie chart 
            plt.pie(expense_summary['Amount'], labels=expense_summary['Category'], autopct='%1.1f%%')
            plt.title('Expenses by Category')
        
        elif chart_type == 'bar':
            # Bar chart
            plt.bar(expense_summary['Category'], expense_summary['Amount'])
            plt.title('Expenses by Category')
            plt.xlabel('Category')
            plt.ylabel('Total Amount')
            plt.xticks(rotation=45)
        
        plt.tight_layout()
        plt.show()

    # Calculate remaining budget
    def remaining_budget(self):
        if self.monthly_budget == 0:
            return "Monthly budget not set"
        return self.monthly_budget - self.total_expenses()

    # Get expenses by category    
    def expenses_by_category(self):
        """Get expenses grouped by category"""
        return self.budget_data.groupby('Category')['Amount'].sum().sort_values(ascending=False)
    
    def plot_spending_trend(self):
        if self.budget_data.empty:
            print("No expenses to plot.")
            return
        
        # Make sure Date is in datetime format and set as index
        data_copy = self.budget_data.copy()
        data_copy['Date'] = pd.to_datetime(data_copy['Date'])
        data_copy.set_index('Date', inplace=True)
        
        # Resample by month and plot
        monthly_data = data_copy.resample('M').sum()['Amount']
        
        plt.figure(figsize=(10, 6))
        monthly_data.plot(kind='line', marker='o')
        plt.title('Spending Trend Over Time')
        plt.xlabel('Date')
        plt.ylabel('Total Amount')
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

    # Generate summary report
    def summary_report(self):
        if self.budget_data.empty:
            print("No expenses recorded.")
            return
        
        total = self.total_expenses()
        category_summary = self.expenses_by_category()
        
        print("\n" + "="*50)
        print("BUDGET SUMMARY REPORT")
        print("="*50)
        print(f"Total Expenses: ${total:.2f}")
        
        if self.monthly_budget > 0:
            remaining = self.remaining_budget()
            print(f"Monthly Budget: ${self.monthly_budget:.2f}")
            print(f"Remaining Budget: ${remaining:.2f}")
            budget_usage = (total / self.monthly_budget) * 100
            print(f"Budget Usage: {budget_usage:.1f}%")
        
        print("\nExpenses by Category:")
        for category, amount in category_summary.items():
            percentage = (amount / total) * 100
            print(f"  {category}: ${amount:.2f} ({percentage:.1f}%)")
        
        print(f"\nNumber of Transactions: {len(self.budget_data)}")
        print(f"Average Expense: ${total/len(self.budget_data):.2f}")
        print("="*50)
    
    def save_to_csv(self, filename="budget_data.csv"):
        """Save budget data to CSV file"""
        self.budget_data.to_csv(filename, index=False)
        print(f"Data saved to {filename}")
    
    def load_from_csv(self, filename="budget_data.csv"):
        """Load budget data from CSV file"""
        try:
            self.budget_data = pd.read_csv(filename)
            self.budget_data['Date'] = pd.to_datetime(self.budget_data['Date'])
            print(f"Data loaded from {filename}")
        except FileNotFoundError:
            print(f"File {filename} not found.")

       
# Example usage with enhanced features
if __name__ == "__main__":
    # Create monitor with monthly budget
    monitor = BudgetMonitor(monthly_budget=1000)
    
    # Add expenses with descriptions
    monitor.add_expense('Food', 150, "Groceries")
    monitor.add_expense('Transport', 60, "Gas")
    monitor.add_expense('Entertainment', 100, "Movies and dining")
    monitor.add_expense('Utilities', 80, "Electricity bill")
    monitor.add_expense('Food', 45, "Restaurant")
    monitor.add_expense('Shopping', 120, "New clothes")  # This will go to 'Others'
    monitor.add_expense('Education', 150, "College books")  # This will go to 'Others'
    
    # Generate reports and visualizations
    monitor.summary_report()
    monitor.plot_expenses('bar')  # Show bar chart
    monitor.plot_expenses('pie')  # Show pie chart
    monitor.plot_spending_trend()
    
    # Save data
    monitor.save_to_csv()
