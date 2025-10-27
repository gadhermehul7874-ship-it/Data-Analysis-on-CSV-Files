# Full Python Script for Sales Data Analysis using Pandas
# This script can be run in IDLE or saved as a .py file.
# It uses sample data (as no CSV was provided). To use a real CSV, uncomment and modify the pd.read_csv line.
# Requires: pandas and matplotlib (install via pip if needed: pip install pandas matplotlib)

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load Data into Pandas DataFrame
# For a real CSV: df = pd.read_csv('your_sales_file.csv')  # Uncomment this and comment the sample below
# Sample sales data (equivalent to loading from CSV)
data = {
    'Date': ['2023-01-01', '2023-01-02', '2023-01-01', '2023-01-03', '2023-01-02', '2023-01-03'],
    'Product': ['A', 'B', 'A', 'C', 'B', 'C'],
    'Region': ['North', 'South', 'East', 'North', 'East', 'South'],
    'Sales': [100, 150, 200, 120, 180, 160]
}
df = pd.DataFrame(data)

# Display the DataFrame
print("Sales DataFrame:")
print(df)
print("\n" + "="*50 + "\n")

# Step 2: GroupBy and Aggregation (Total Sales by Region)
regional_sales = df.groupby('Region')['Sales'].sum()
print("Total Sales by Region:")
print(regional_sales)
print("\n" + "="*50 + "\n")

# Additional: Sales by Product
product_sales = df.groupby('Product')['Sales'].sum()
print("Total Sales by Product:")
print(product_sales)
print("\n" + "="*50 + "\n")

# Step 3: Visualizations
# Bar Chart for Regional Sales
plt.figure(figsize=(8, 5))
regional_sales.plot(kind='bar', color=['skyblue', 'lightgreen', 'orange'])
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Sales ($)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('regional_sales_chart.png')  # Saves the chart as PNG
plt.show()  # Displays the chart (in IDLE, it may pop up a window)

# Bar Chart for Product Sales
plt.figure(figsize=(8, 5))
product_sales.plot(kind='bar', color=['red', 'blue', 'purple'])
plt.title('Total Sales by Product')
plt.xlabel('Product')
plt.ylabel('Sales ($)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('product_sales_chart.png')  # Saves the chart as PNG
plt.show()  # Displays the chart

# Step 4: Key Insights (Printed Summary)
total_sales = df['Sales'].sum()
east_pct = (regional_sales['East'] / total_sales) * 100
print(f"Key Insights:")
print(f"- Total Sales: ${total_sales:,}")
print(f"- East Region: ${regional_sales['East']:,} ({east_pct:.1f}% of total)")
print(f"- Top Product: {product_sales.idxmax()} with ${product_sales.max():,}")
print("\nAnalysis Complete! Check saved PNG files for charts.")

# Optional: Export aggregated data to CSV for further use
regional_sales.to_csv('regional_sales_summary.csv')
product_sales.to_csv('product_sales_summary.csv')
print("- Aggregated summaries exported to CSV files.")
