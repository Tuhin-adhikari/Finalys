import csv
from datetime import datetime

DATE_FORMAT = "%Y-%m-%d"

def load_statements(file_path = 'statements.csv'):
    """
    Loads and cleans transaction statements from a CSV file
    Returns a list of dictionaries.
    """
    
    statements = []
    with open(file_path, newline="", encoding="utf-8", mode = 'r') as file:
        reader = csv.DictReader(file)
        
        for row in reader:
            try:
                transaction = {
                    "date": datetime.strptime(row["date"].strip(), DATE_FORMAT).date(),
                    "type": row["type"].strip().lower(),
                    "amount": float(row["amount"]),
                    "category": row["category"].strip().lower(),
                    "base_budget": float(row["base_budget"]) if row["base_budget"] else 0.0,
                    "note": row["note"].strip()
                }
                
                statements.append(transaction)
                
            except ValueError as e:
                print(f"Skilling invalid row : {row}")
                print(f"Error: {e}")
    return statements