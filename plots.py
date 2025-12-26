import matplotlib.pyplot as plt


def plot_weekly_expenses(weekly_data):
    """
    weekly_data: {(year, week): total_expense}
    """
    weeks = [f"{y}-W{w}" for (y, w) in weekly_data.keys()]
    expenses = list(weekly_data.values())

    plt.figure()
    plt.bar(weeks, expenses)
    plt.xlabel("Week")
    plt.ylabel("Total Expense")
    plt.title("Weekly Expenses")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_monthly_expenses(monthly_data):
    """
    monthly_data: {(year, month): total_expense}
    """
    months = [f"{y}-{m:02d}" for (y, m) in monthly_data.keys()]
    expenses = list(monthly_data.values())

    plt.figure()
    plt.plot(months, expenses, marker="o")
    plt.xlabel("Month")
    plt.ylabel("Total Expense")
    plt.title("Monthly Expenses")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def plot_category_distribution(category_data):
    """
    category_data: {category: total_expense}
    """
    labels = category_data.keys()
    sizes = category_data.values()

    plt.figure()
    plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140)
    plt.title("Expense Distribution by Category")
    plt.tight_layout()
    plt.show()

def plot_budget_vs_actual(budget_data):
    """
    budget_data: list of dicts
    Each dict contains date, spent, expected, deviation
    """
    dates = [str(d["date"]) for d in budget_data]
    spent = [d["spent"] for d in budget_data]
    expected = [d["expected"] for d in budget_data]

    plt.figure()
    plt.plot(dates, spent, label="Actual Spend", marker="o")
    plt.plot(dates, expected, label="Base Budget", linestyle="--")
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Budget vs Actual Spending")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()
