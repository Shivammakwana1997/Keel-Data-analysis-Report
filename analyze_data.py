import pandas as pd

df = pd.read_csv(r'a:\bi bank\fact_so_ops.csv')

print("=== REWORK ANALYSIS ===")
rework_count = int(df['Rework'].sum())
total_ops = len(df)
print(f"Total Ops: {total_ops}")
print(f"Rework Ops: {rework_count}")
print(f"Rework Pct: {rework_count/total_ops*100:.2f}")

print("\n=== MISSED ACTIVE (DELAYED) ===")
missed = int(df['Missed Active Flag'].sum())
print(f"Missed Active: {missed}")
print(f"Missed Pct: {missed/total_ops*100:.2f}")

print("\n=== OP STATUS BREAKDOWN ===")
print(df['Op Status'].value_counts().to_string())

print("\n=== PARALLEL OPERATION ===")
print(df['Parallel Operation'].value_counts().to_string())

print("\n=== TOP 15 WORK CENTERS BY COUNT ===")
print(df['Region.WC'].value_counts().head(15).to_string())

print("\n=== REWORK BY WORK CENTER (TOP 15) ===")
rw = df[df['Rework']==True].groupby('Region.WC').size().sort_values(ascending=False).head(15)
print(rw.to_string())

print("\n=== LABOR HOURS STATS ===")
planned = df['Planned Labor Hours'].sum()
actual = df['Actual Labor Hours'].sum()
planned_setup = df['Planned Labor Setup Hours'].sum()
actual_setup = df['Actual Labor Setup Hours'].sum()
print(f"Total Planned Hours: {planned:.0f}")
print(f"Total Actual Hours: {actual:.0f}")
print(f"Variance: {actual - planned:.0f}")
print(f"Total Planned Setup: {planned_setup:.0f}")
print(f"Total Actual Setup: {actual_setup:.0f}")
print(f"Setup Variance: {actual_setup - planned_setup:.0f}")

print("\n=== REWORK BY PROJECT (TOP 10) ===")
rw_proj = df[df['Rework']==True].groupby('Proj.Sub').size().sort_values(ascending=False).head(10)
print(rw_proj.to_string())

print("\n=== DELAYED BY PROJECT (TOP 10) ===")
d_proj = df[df['Missed Active Flag']==True].groupby('Proj.Sub').size().sort_values(ascending=False).head(10)
print(d_proj.to_string())

print("\n=== DELAYED BY WORK CENTER (TOP 15) ===")
d_wc = df[df['Missed Active Flag']==True].groupby('Region.WC').size().sort_values(ascending=False).head(15)
print(d_wc.to_string())

print("\n=== REWORK RATE BY PARALLEL ===")
for val in df['Parallel Operation'].unique():
    sub = df[df['Parallel Operation'] == val]
    rw_rate = sub['Rework'].sum() / len(sub) * 100
    print(f"  {val}: {rw_rate:.2f}% rework ({int(sub['Rework'].sum())}/{len(sub)})")

print("\n=== UNIQUE SHOP ORDERS ===")
print(f"Unique Shop Orders: {df['Shop Order'].nunique()}")

print("\n=== UNIQUE PROJECTS ===")
print(f"Unique Projects: {df['Proj.Sub'].nunique()}")

print("\n=== LABOR BY TOP 10 WORK CENTERS ===")
wc_labor = df.groupby('Region.WC').agg(
    planned=('Planned Labor Hours', 'sum'),
    actual=('Actual Labor Hours', 'sum'),
    count=('Shop Order', 'size')
).sort_values('actual', ascending=False).head(10)
wc_labor['variance'] = wc_labor['actual'] - wc_labor['planned']
wc_labor['eff_pct'] = (wc_labor['actual'] / wc_labor['planned'] * 100).round(1)
print(wc_labor.to_string())

print("\n=== REWORK + DELAY CROSS ANALYSIS ===")
both = df[(df['Rework']==True) & (df['Missed Active Flag']==True)]
print(f"Ops with BOTH Rework AND Delay: {len(both)}")
rework_only = df[(df['Rework']==True) & (df['Missed Active Flag']==False)]
print(f"Rework Only (no delay): {len(rework_only)}")
delay_only = df[(df['Rework']==False) & (df['Missed Active Flag']==True)]
print(f"Delay Only (no rework): {len(delay_only)}")
