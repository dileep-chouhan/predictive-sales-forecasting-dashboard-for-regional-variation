import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
# --- 1. Synthetic Data Generation ---
np.random.seed(42) # for reproducibility
regions = ['North', 'South', 'East', 'West']
dates = pd.date_range(start='2023-01-01', periods=12, freq='M')
data = {
    'Date': np.repeat(dates, len(regions)),
    'Region': regions * len(dates),
    'Sales': np.random.randint(500, 2000, size=len(dates) * len(regions))
}
df = pd.DataFrame(data)
#Adding noise to simulate real-world data
df['Sales'] += np.random.normal(0, 100, size=len(df))
# --- 2. Data Cleaning and Analysis ---
# Ensure 'Sales' are non-negative
df['Sales'] = df['Sales'].apply(lambda x: max(0, x))
# Calculate monthly sales per region
monthly_sales = df.groupby(['Date', 'Region'])['Sales'].sum().reset_index()
#Calculate yearly sales per region
yearly_sales = df.groupby(['Region'])['Sales'].sum().reset_index()
# --- 3. Visualization ---
# Matplotlib for a simple line plot
plt.figure(figsize=(10, 6))
sns.lineplot(x='Date', y='Sales', hue='Region', data=monthly_sales)
plt.title('Monthly Sales Trend by Region')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.grid(True)
plt.tight_layout()
plt.savefig('monthly_sales_trend.png')
print("Plot saved to monthly_sales_trend.png")
# Plotly for an interactive bar chart
fig = px.bar(yearly_sales, x='Region', y='Sales', title='Yearly Sales by Region')
fig.write_image("yearly_sales_by_region.png")
print("Plot saved to yearly_sales_by_region.png")
#Example of identifying high-potential and at-risk areas (simple example)
#In a real-world scenario, more sophisticated methods like time series analysis would be used.
average_sales = yearly_sales['Sales'].mean()
high_potential = yearly_sales[yearly_sales['Sales'] > average_sales * 1.5]
at_risk = yearly_sales[yearly_sales['Sales'] < average_sales * 0.5]
print("\nHigh-potential regions:")
print(high_potential)
print("\nAt-risk regions:")
print(at_risk)