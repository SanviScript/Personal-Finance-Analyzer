import csv
import random
from datetime import datetime, timedelta

def generate_data(num_days=180):
    random.seed(42)
    start_date = datetime.now() - timedelta(days=num_days)
    
    categories = ['Food & Dining', 'Transportation', 'Utilities', 'Entertainment', 'Shopping', 'Health']
    weights = [0.35, 0.15, 0.20, 0.10, 0.15, 0.05]
    
    data = []
    data.append(['Date', 'Category', 'Amount', 'Description'])
    
    for i in range(num_days):
        num_transactions = random.randint(1, 4)
        for _ in range(num_transactions):
            date = start_date + timedelta(days=i)
            # Choose category based on weights
            category = random.choices(categories, weights=weights)[0]
            
            if category == 'Utilities':
                amount = random.uniform(50, 200) if date.day < 5 else 0
                if amount == 0: continue
            elif category == 'Food & Dining': amount = random.uniform(10, 80)
            elif category == 'Transportation': amount = random.uniform(15, 50)
            elif category == 'Entertainment': amount = random.uniform(20, 150)
            elif category == 'Shopping': amount = random.uniform(30, 250)
            elif category == 'Health': amount = random.uniform(20, 100)
            
            amount *= (1 + (i / num_days) * 0.1)
            
            data.append([date.strftime('%Y-%m-%d'), category, round(amount, 2), f'Sample {category} expense'])
            
    with open('sample_data.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data)
    print("Generated sample_data.csv successfully!")

if __name__ == '__main__':
    generate_data()
