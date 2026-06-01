import pandas as pd
import numpy as np

def convert_dates(df, date_columns):
    for col in date_columns:
        if col in df.columns:
            # parse dates, coerce errors to NaT
            df[col] = pd.to_datetime(df[col], errors='coerce')
    return df

def format_dates_to_iso(df, date_columns):
    for col in date_columns:
        if col in df.columns:
            df[col] = df[col].dt.strftime('%Y-%m-%d')
    return df

print("Loading data...")
# Load datasets
fact_so_ops = pd.read_csv('fact_so_ops.csv')
dim_shop_order = pd.read_csv('dim_shop_order.csv')
dim_subproject = pd.read_csv('dim_subproject.csv')
dim_work_center = pd.read_csv('dim_work_center.csv')

print("Processing dates...")
fact_date_cols = ['Op Start Date', 'Op Finish Date', 'Baseline Start', 'Baseline Finish', 
                  'Actual Start Date', 'Actual Finish Date', 'Last Worked Date', 'Operation Closed Date']
shop_order_date_cols = ['Entered Date', 'Released Date', 'Need Date', 'Start Date', 'Finish Date', 'Close Date']

fact_so_ops = convert_dates(fact_so_ops, fact_date_cols)
dim_shop_order = convert_dates(dim_shop_order, shop_order_date_cols)

print("Extracting min and max dates for Calendar Table...")
# Find min and max dates across fact and shop order
all_dates = []
for col in fact_date_cols:
    if col in fact_so_ops.columns:
        all_dates.append(fact_so_ops[col].min())
        all_dates.append(fact_so_ops[col].max())

for col in shop_order_date_cols:
    if col in dim_shop_order.columns:
        all_dates.append(dim_shop_order[col].min())
        all_dates.append(dim_shop_order[col].max())

all_dates = [d for d in all_dates if pd.notna(d)]
min_date = min(all_dates)
max_date = max(all_dates)

print(f"Date range detected: {min_date.date()} to {max_date.date()}")

print("Generating dim_date.csv...")
# Create Date Table
date_range = pd.date_range(start=min_date, end=max_date, freq='D')
dim_date = pd.DataFrame({'Date': date_range})
dim_date['Year'] = dim_date['Date'].dt.year
dim_date['MonthNum'] = dim_date['Date'].dt.month
dim_date['MonthName'] = dim_date['Date'].dt.strftime('%B')
dim_date['Quarter'] = 'Q' + dim_date['Date'].dt.quarter.astype(str)
dim_date['WeekNum'] = dim_date['Date'].dt.isocalendar().week
dim_date['DayOfWeek'] = dim_date['Date'].dt.day_name()
dim_date['Date'] = dim_date['Date'].dt.strftime('%Y-%m-%d') # format date to iso

print("Formatting dates to ISO in source tables...")
fact_so_ops = format_dates_to_iso(fact_so_ops, fact_date_cols)
dim_shop_order = format_dates_to_iso(dim_shop_order, shop_order_date_cols)

print("Enforcing numeric types...")
# Ensure numeric columns
numeric_cols_fact = ['Planned Labor Hours', 'Planned Labor Setup Hours', 'Actual Labor Hours', 'Actual Labor Setup Hours']
for col in numeric_cols_fact:
    if col in fact_so_ops.columns:
        fact_so_ops[col] = pd.to_numeric(fact_so_ops[col], errors='coerce')

if 'Avg Direct Rate (Ballpark)' in dim_work_center.columns:
    dim_work_center['Avg Direct Rate (Ballpark)'] = pd.to_numeric(dim_work_center['Avg Direct Rate (Ballpark)'], errors='coerce')

print("Saving cleaned files...")
# Save cleaned CSVs
fact_so_ops.to_csv('clean_fact_so_ops.csv', index=False)
dim_shop_order.to_csv('clean_dim_shop_order.csv', index=False)
dim_subproject.to_csv('clean_dim_subproject.csv', index=False)
dim_work_center.to_csv('clean_dim_work_center.csv', index=False)
dim_date.to_csv('dim_date.csv', index=False)

print("All files processed and saved successfully!")
