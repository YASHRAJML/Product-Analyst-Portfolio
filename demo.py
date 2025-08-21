"""
Product Analyst Portfolio - Sample Analytics Code
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def generate_sample_metrics():
    # Generate sample user engagement data
    dates = pd.date_range('2023-01-01', '2023-12-31', freq='D')
    data = {
        'date': dates,
        'dau': np.random.randint(1000, 2000, len(dates)),
        'revenue': np.random.uniform(5000, 15000, len(dates))
    }
    return pd.DataFrame(data)

def create_engagement_chart():
    df = generate_sample_metrics()
    plt.figure(figsize=(12, 6))
    plt.plot(df['date'], df['dau'])
    plt.title('Daily Active Users - 2023')
    plt.xlabel('Date')
    plt.ylabel('DAU')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
    return df

if __name__ == "__main__":
    print("Product Analyst Portfolio Demo")
    print("=============================")
    df = create_engagement_chart()
    print(f"Generated {len(df)} days of sample data")
    print(f"Average DAU: {df['dau'].mean():.0f}")
    print(f"Total Revenue: ")
