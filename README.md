Sales Data Analysis with Pandas



A simple Python script to analyze sales data from a CSV file (or sample data) using Pandas for grouping, aggregation, and Matplotlib for visualizations. This provides basic insights like total sales by region and product.
Features

Load sales data from CSV or use sample data.
Aggregate sales using groupby() and sum().
Generate bar charts for regional and product sales (saved as PNG files).
Print key insights and export summaries to CSV.
Runs in IDLE, terminal, or Jupyter Notebook.

Requirements

Python 3.8+
Pandas (pip install pandas)
Matplotlib (pip install matplotlib)

Installation

Clone or download this repository (or just save the script as sales_analysis.py).
Install dependencies:
textpip install pandas matplotlib

(Optional) Prepare your CSV file with columns: Date, Product, Region, Sales.

Usage
Run the script directly:
text
python data.py
Input

Sample Data: The script uses built-in sample data if no CSV is provided.
Real CSV: Uncomment the pd.read_csv('your_sales_file.csv') line in the code and provide a file with the expected columns.

Output

Console: Prints the DataFrame, aggregated sales, and key insights.
Charts: Saves regional_sales_chart.png and product_sales_chart.png.
Exports: Creates regional_sales_summary.csv and product_sales_summary.csv.

Example Console Output
textSales DataFrame:
         Date Product Region  Sales
0  2023-01-01       A  North    100
1  2023-01-02       B  South    150
2  2023-01-01       A   East    200
3  2023-01-03       C  North    120
4  2023-01-02       B   East    180
5  2023-01-03       C  South    160

==================================================

Total Sales by Region:
Region
East     380
North    220
South    310
Name: Sales, dtype: int64

==================================================

Total Sales by Product:
Product
A    300
B    330
C    280
Name: Sales, dtype: int64

==================================================

Key Insights:
- Total Sales: $1,110
- East Region: $380 (34.2% of total)
- Top Product: B with $330

Analysis Complete! Check saved PNG files for charts.
- Aggregated summaries exported to CSV files.
Example Charts

Regional Sales Bar Chart: Bars for East ($380), South ($310), North ($220).
Product Sales Bar Chart: Bars for B ($330), A ($300), C ($280).

Code Structure

Step 1: Load data into DataFrame.
Step 2: Group and aggregate (regions/products).
Step 3: Plot and save charts.
Step 4: Print insights and export.

Full script: sales_analysis.py
Extending the Analysis

Add more aggregations (e.g., df.groupby(['Region', 'Product'])['Sales'].sum()).
Include time-series plots with pd.to_datetime(df['Date']).
Handle larger datasets by adding data cleaning (e.g., df.dropna()).

License
MIT License - Feel free to use and modify.
