import pandas as pd

df = pd.read_csv(r'a:\bi bank\fact_so_ops.csv')
dim_wc = pd.read_csv(r'a:\bi bank\dim_work_center.csv')
dim_so = pd.read_csv(r'a:\bi bank\dim_shop_order.csv')
dim_sp = pd.read_csv(r'a:\bi bank\dim_subproject.csv')

print("=== DIM_WORK_CENTER ===")
print("Columns:", list(dim_wc.columns))
print("Shape:", dim_wc.shape)
print(dim_wc.head(5).to_string())

print("\n=== DIM_SHOP_ORDER ===")
print("Columns:", list(dim_so.columns))
print("Shape:", dim_so.shape)
print(dim_so.head(5).to_string())

print("\n=== DIM_SUBPROJECT ===")
print("Columns:", list(dim_sp.columns))
print("Shape:", dim_sp.shape)
print(dim_sp.head(5).to_string())

# Ops by project
print("\n=== OPS BY TOP PROJECTS ===")
top_proj = df["Proj.Sub"].value_counts().head(10)
print(top_proj.to_string())

for proj in top_proj.index[:8]:
    sub = df[df["Proj.Sub"] == proj]
    rw = int(sub["Rework"].sum())
    planned = sub["Planned Labor Hours"].sum()
    actual = sub["Actual Labor Hours"].sum()
    statuses = sub["Op Status"].value_counts().to_dict()
    print(f"\n--- {proj} ---")
    print(f"  Total Ops: {len(sub)}")
    print(f"  Rework: {rw} ({rw/len(sub)*100:.1f}%)")
    print(f"  Planned Hrs: {planned:.0f}")
    print(f"  Actual Hrs: {actual:.0f}")
    print(f"  Variance: {actual - planned:.0f}")
    print(f"  Status: {statuses}")

# WC with plant names
print("\n=== DIM_WORK_CENTER FULL ===")
print(dim_wc.to_string())
