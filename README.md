# Expense Report Automation with Charts

## Project Description
This project automates monthly expense reports using Python. It reads expense data from a CSV file, analyses spending and generates graphical charts.

## Technologies Used
- Python
- Pandas
- Matplotlib
- CSV

## Features
1. Reads expense data from a CSV file.
2. Skips missing and negative amounts.
3. Calculates monthly spending.
4. Calculates category-wise spending.
5. Finds the three largest expenses each month.
6. Generates a category bar chart.
7. Generates a monthly spending line chart.
8. Saves the expense summary automatically.

## How to Run

Install required libraries:

```bash
pip install pandas matplotlib openpyxl
```

Run the program:

```bash
python expense_report.py expenses.csv
```

## Output Files
- category_chart.png
- monthly_chart.png
- summary.txt

## Author
Your Name