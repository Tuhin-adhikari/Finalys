from data import load_statements
from analysis import calculate_totals, weekly_summary, monthly_summary, category_summary, budget_deviation
from plots import plot_weekly_expenses, plot_monthly_expenses, plot_category_distribution, plot_budget_vs_actual
import matplotlib.pyplot as plt

transactions = load_statements()

print(calculate_totals(transactions))
print(weekly_summary(transactions))
print(monthly_summary(transactions))
print(category_summary(transactions))
plt.ylabel("Amount")
print(budget_deviation(transactions))
plot_weekly_expenses(weekly_summary(transactions))
plot_monthly_expenses(monthly_summary(transactions))
plot_category_distribution(category_summary(transactions))  
plot_budget_vs_actual(budget_deviation(transactions))