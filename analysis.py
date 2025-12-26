from collections import defaultdict

def calculate_totals(transactions):
    """
    Returns the total income, total expenses, and net savings.
    """
    total_income = 0.0
    total_expenses = 0.0
    
    for t in transactions:
        if t["type"] == "income":
            total_income += t["amount"]
        elif t["type"] == "expense":
            total_expenses += t["amount"]
            
    savings = total_income - total_expenses
    return total_income, total_expenses, savings


#Weekly Summary

def weekly_summary(transactions):
    """
    Groups expenses by ISO week.
    Returns: { (year, week): total_expense }
    """
    
    weekly_data = defaultdict(float)
    
    for t in transactions:
        if t["type"] == "expense":
            year, week, _ = t["date"].isocalendar()
            weekly_data[(year, week)] += t["amount"]
            
    return dict(weekly_data)

# Monthly Summary

def monthly_summary(transactions):
    """
    Groups expenses by month.
    Returns: { (year, month): total_expense }
    """
    monthly_data = defaultdict(float)

    for t in transactions:
        if t["type"] == "expense":
            key = (t["date"].year, t["date"].month)
            monthly_data[key] += t["amount"]

    return dict(monthly_data)


# Category Summary

def category_summary(transactions):
    """
    Returns total expenses per category.
    """
    
    categories = defaultdict(float)
    
    for t in transactions:
        if t["type"] == "expense":
            categories[t["category"]] += t["amount"]
            
    return dict(categories)

# Budget Deviation Analysis

def budget_deviation(transactions):
    """
    Calculates daily budget deviation.
    Returns list of dicts with date, spent, expected, deviation.
    """

    daily_data = defaultdict(lambda: {"spent": 0.0, "expected": 0.0})

    for t in transactions:
        date_key = t["date"]  # already a date object

        if t["type"] == "expense":
            daily_data[date_key]["spent"] += t["amount"]
            daily_data[date_key]["expected"] += t["base_budget"]

    results = []

    for date, values in daily_data.items():
        deviation = values["spent"] - values["expected"]
        results.append({
            "date": date,
            "spent": values["spent"],
            "expected": values["expected"],
            "deviation": deviation
        })

    return results
