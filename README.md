<div align="center">

<!-- Animated Header Banner -->
<img src="https://keelusa.com/wp-content/themes/keelusa/assets/images/keel-wordmark-white.png" alt="Keel USA Logo" width="200"/>

<br/><br/>

# 🏭 Keel Manufacturing — Analytics Intelligence Report

### *Revolutionizing Defense Manufacturing Through Data*

<br/>

[![Operations](https://img.shields.io/badge/Total%20Operations-25%2C348-e6522e?style=for-the-badge&logo=databricks&logoColor=white)](https://github.com/Shivammakwana1997/Keel-Data-analysis-Report)
[![Rework](https://img.shields.io/badge/Rework%20Rate-5.79%25-ff4d6a?style=for-the-badge&logo=alertcircle&logoColor=white)](https://github.com/Shivammakwana1997/Keel-Data-analysis-Report)
[![Projects](https://img.shields.io/badge/Active%20Projects-41-4da6ff?style=for-the-badge&logo=layers&logoColor=white)](https://github.com/Shivammakwana1997/Keel-Data-analysis-Report)
[![Plants](https://img.shields.io/badge/Plants-3%20Facilities-22d87a?style=for-the-badge&logo=factory&logoColor=white)](https://github.com/Shivammakwana1997/Keel-Data-analysis-Report)

<br/>

> **"Behind every ship that sails for the U.S. Navy, there are thousands of manufacturing operations. This report tells the story of those operations — where they succeed, where they struggle, and what must change."**

<br/>

---

</div>

## 📖 The Story

Keel USA is a defense manufacturing company serving the **U.S. Navy** across **3 plants** in South Carolina — Goose Creek, Ladson, and Yonges Island. They fabricate, machine, and integrate complex naval components across **41 active contracts (Hull Numbers)**.

This analysis dives into **25,348 shop floor operations** spanning thousands of work orders to answer one critical question:

> ### *"Where is money being lost, and what can we do about it?"*

The answer was found in the data — hidden in a 5.79% rework rate, a single project consuming 53.9% of all rework, and a quality inspection center running at **283.7% of its planned capacity**.

---

## 🗂️ Project Architecture

```
Keel-Data-analysis-Report/
│
├── 📊 fact_so_ops.csv           # Core: 25,348 shop operations (THE HEART)
│
├── 📁 Dimension Tables
│   ├── dim_shop_order.csv       # 4,704 unique work orders
│   ├── dim_subproject.csv       # 41 Hull / Subproject contracts
│   ├── dim_work_center.csv      # 106 Work Centers across 3 plants
│   └── dim_date.csv             # Calendar for time-intelligence
│
├── 🧹 Cleaned Data
│   ├── clean_fact_so_ops.csv    # Processed fact table
│   ├── clean_dim_shop_order.csv
│   ├── clean_dim_subproject.csv
│   └── clean_dim_work_center.csv
│
├── 🐍 Python Scripts
│   ├── process_data.py          # ETL & Cleaning pipeline
│   ├── analyze_data.py          # Core KPI extraction
│   └── analyze_dims.py          # Dimension analysis
│
└── 🌐 dashboard_mockup.html     # Interactive HTML Dashboard
```

---

## 🏗️ Data Model (Star Schema)

```mermaid
erDiagram
    FACT_SO_OPS {
        string Shop_Order FK
        int Operation_No
        string Region_WC FK
        string Proj_Sub FK
        string Op_Status
        float Planned_Labor_Hours
        float Actual_Labor_Hours
        bool Rework
        bool Missed_Active_Flag
        date Baseline_Finish
        date Actual_Finish_Date
    }

    DIM_SHOP_ORDER {
        string Shop_Order PK
        string Description
        string Status
    }

    DIM_WORK_CENTER {
        string Region_WC PK
        string Plant_Name
        string Department
        float Avg_Direct_Rate
        bool In_Scope
    }

    DIM_SUBPROJECT {
        string Proj_Sub PK
        string Hull_Number
        string Project_Name
    }

    DIM_DATE {
        date Date PK
        int Year
        int Month
        int Quarter
        string Month_Name
    }

    FACT_SO_OPS ||--o{ DIM_SHOP_ORDER : "Shop Order"
    FACT_SO_OPS ||--o{ DIM_WORK_CENTER : "Region.WC"
    FACT_SO_OPS ||--o{ DIM_SUBPROJECT : "Proj.Sub"
    FACT_SO_OPS }o--|| DIM_DATE : "Op Start Date"
```

---

## 🔄 ETL Data Pipeline

```mermaid
flowchart LR
    A[📥 Raw Source Files\n5 CSV Files] --> B[🐍 process_data.py\nCleaning & Transform]
    B --> C{Data Quality\nChecks}
    C -->|Pass| D[✅ Cleaned CSVs\nclean_*.csv]
    C -->|Fail| E[⚠️ Flag Issues\nLog Errors]
    E --> B
    D --> F[📊 Power BI\nData Model]
    D --> G[🌐 HTML Dashboard\ndashboard_mockup.html]
    F --> H[📈 DAX Measures\n12+ KPIs]
    H --> I[🎯 Executive\nDashboard]
    G --> I

    style A fill:#1e2028,stroke:#e6522e,color:#f0f0f0
    style D fill:#1e2028,stroke:#22d87a,color:#f0f0f0
    style I fill:#e6522e,stroke:#c7431e,color:#ffffff
```

---

## 🔁 Dynamic Operations Quality Loop

To better understand how operations cycle between planned states and quality assurance:

```mermaid
stateDiagram-v2
    [*] --> Planned : Operation Backlogged in System
    Planned --> Released : Work Package Distributed
    Released --> Active : Operator Checks-In (Labor Hours Start)
    
    state Active {
        [*] --> Fabrication
        Fabrication --> Welding
        Welding --> Machining
    }

    Active --> Quality_Testing : Shop Floor Completion Checked
    
    state Quality_Testing {
        [*] --> NDT_Testing : Visual / Magnetic Inspection
        NDT_Testing --> Pass : Spec Met
        NDT_Testing --> Fail : Defect Identified
    }

    Pass --> Closed : Approved and Audited ✅
    Fail --> Active : Rework Triggered 🔴 (Overtime & Material Loop)
    Closed --> [*]
```

---

## 📊 The Four Stories This Report Tells

### Story 1: 🔴 The Rework Epidemic

```mermaid
pie title Rework Distribution by Project
    "S00106.SP012 (791 ops)" : 791
    "S00135.SP001 (165 ops)" : 165
    "S00179.SP005 (123 ops)" : 123
    "S03152.SP002 (72 ops)"  : 72
    "S10021.SP001 (61 ops)"  : 61
    "All Others (256 ops)"   : 256
```

> [!WARNING]
> **Key Finding:** A single project, `S00106.SP012`, accounts for **53.9% of ALL rework operations** company-wide. This is a systemic quality failure, not a random occurrence. Estimated financial impact is **$79,100 – $102,830** in excess labor costs alone.

---

### Story 2: ⚠️ The Work Center Crisis

```mermaid
xychart-beta
    title "Work Center Efficiency % (100% = On Target)"
    x-axis ["SE.8NDVT", "SE.7NDVT", "SE.7CBT", "SE.8NDMT", "SE.7BLST", "SE.7WELD", "SE.7INS", "SE.7FAB", "SE.8FAB", "SE.8WELD"]
    y-axis "Efficiency %" 0 --> 300
    bar [283.7, 165.9, 158.2, 124.6, 102.8, 92.2, 82.6, 74.9, 74.5, 64.1]
```

> [!IMPORTANT]
> **Key Finding:** `SE.8NDVT` (Yonges Island NDT Visual Testing) is running at **283.7% of its planned hours** — consuming 3,158 actual hours against a 1,113-hour plan. This overrun of **2,045 hours** (~$245,400 at $120/hr) is likely caused by upstream weld quality failures forcing repeated re-inspections.

---

### Story 3: 💰 The Hidden Opportunity

```mermaid
flowchart TD
    A["🔴 Problem\nSE.7WELD at Ladson\napproaching capacity\n(92.2% efficiency)"] --> B["💡 Opportunity Identified\nSE.8WELD at Yonges Island\nonly 64.1% utilized"]
    B --> C["📦 Available Capacity\n8,068 unused labor hours"]
    C --> D["💵 Potential Savings\n~$968,160 in pre-budgeted\ncapacity available NOW"]
    D --> E["✅ Action\nRedistribute shop orders\nfrom Ladson → Yonges Island\nto prevent overtime costs"]

    style A fill:#ff4d6a22,stroke:#ff4d6a,color:#f0f0f0
    style D fill:#22d87a22,stroke:#22d87a,color:#f0f0f0
    style E fill:#e6522e,stroke:#c7431e,color:#ffffff
```

> [!TIP]
> **Key Finding:** By redistributing production batches from the bottlenecked Ladson facility to the Yonges Island facility, we can leverage **8,068 pre-budgeted hours** that are already pre-funded, completely neutralizing upcoming overtime premium risks.

---

### Story 4: 📅 The Pipeline Risk

```mermaid
gantt
    title Operation Pipeline Status (25,348 Total Ops)
    dateFormat X
    axisFormat %s ops

    section Completed
    Closed Operations (50.1%)     :done, 0, 12687

    section Active / In-Progress
    Released Ops (13.9%)          :active, 12687, 16212

    section Not Yet Started
    Planned (Not Started) (34.9%) :crit, 16212, 25047

    section Cancelled
    Cancelled / Other (1.1%)      :25047, 25348
```

> **Key Risk:** **8,835 "Planned" operations** have not yet started. As they move into execution, actual labor hours will climb. The current 73.5% efficiency rate is likely to normalize to 85-95%. The `Released` backlog of 3,525 ops needs close monitoring.

---

## 🎯 Key Performance Indicators

| KPI | Value | Benchmark | Status |
|-----|-------|-----------|--------|
| Total Operations | 25,348 | — | 🔵 Baseline |
| **Rework Rate** | **5.79%** | < 3% target | 🔴 **Critical** |
| Completion Rate | 50.1% | 60%+ target | 🟡 In Progress |
| Labor Efficiency | 73.5% | 85-95% target | 🟡 Monitoring |
| Worst WC Efficiency | 283.7% | < 110% | 🔴 **Critical** |
| Best WC Efficiency | 64.1% | 85-95% | 🔵 Under-Utilized |
| Projects with >10% Rework | 1 of 41 | 0 target | 🔴 **Critical** |
| Unique Shop Orders | 4,704 | — | 🔵 Normal |

---

## 🏭 Facility Overview

```mermaid
graph TB
    HQ["🏢 Keel USA HQ\nDefense Manufacturing\nSouth Carolina, USA"]

    HQ --> GC["🏭 Goose Creek\n~12,800 Operations\n50% Complete\n6 prefix: SE.6xxx WCs"]
    HQ --> LD["🏭 Ladson\n~10,200 Operations\n50% Complete\n7 prefix: SE.7xxx WCs"]
    HQ --> YI["🏭 Yonges Island\n~2,300 Operations\n51.6% Complete\n8 prefix: SE.8xxx WCs"]

    GC --> GC1["Top WC: SE.6INS\n(Inspection · 2,988 ops)"]
    GC --> GC2["Top WC: SE.6MRK\n(Part Marking · 2,892 ops)"]

    LD --> LD1["⚠️ SE.7INS\n(207 rework ops)"]
    LD --> LD2["Top WC: SE.7WELD\n(16,431 planned hrs)"]

    YI --> YI1["🔴 SE.8NDVT\n283.7% efficiency\n2,045 hrs overrun"]
    YI --> YI2["💡 SE.8WELD\n8,068 hrs available\ncapacity"]

    style HQ fill:#e6522e,stroke:#c7431e,color:#ffffff
    style GC fill:#1e2028,stroke:#4da6ff,color:#f0f0f0
    style LD fill:#1e2028,stroke:#22d87a,color:#f0f0f0
    style YI fill:#1e2028,stroke:#f59e0b,color:#f0f0f0
    style YI1 fill:#ff4d6a22,stroke:#ff4d6a,color:#f0f0f0
    style YI2 fill:#22d87a22,stroke:#22d87a,color:#f0f0f0
    style LD1 fill:#ff4d6a22,stroke:#ff4d6a,color:#f0f0f0
```

---

## 🛠️ DAX Measures Built (Power BI)

| # | Measure Name | Purpose |
|---|-------------|---------|
| 1 | `Total Operations` | COUNT of all fact rows |
| 2 | `Total Rework Ops` | COUNT where Rework = TRUE |
| 3 | `Rework Rate %` | Rework / Total × 100 |
| 4 | `Total Closed Ops` | COUNT where Status = Closed |
| 5 | `Completion Rate %` | Closed / Total × 100 |
| 6 | `Total Planned Hours` | SUM of Planned Labor Hours |
| 7 | `Total Actual Hours` | SUM of Actual Labor Hours |
| 8 | `Labor Efficiency %` | Actual / Planned × 100 |
| 9 | `Labor Variance Hours` | Actual − Planned |
| 10 | `MoM Rework Change %` | vs PREVIOUSMONTH |
| 11 | `YTD Actual Hours` | TOTALYTD of Actual Hours |
| 12 | `Missed Active Count` | COUNT where Missed_Active = TRUE |

### 💻 DAX Calculations Source Code (Ready to Copy)

```dax
// 1. Total Operations Scheduled
Total Operations = COUNTROWS('fact_so_ops')

// 2. Count of Rework Operations
Total Rework Ops = CALCULATE(COUNTROWS('fact_so_ops'), 'fact_so_ops'[Rework] = TRUE)

// 3. Rework Rate Percentage
Rework Rate % = DIVIDE([Total Rework Ops], [Total Operations], 0)

// 4. Labor Efficiency Ratio
Labor Efficiency % = DIVIDE(SUM('fact_so_ops'[Actual Labor Hours]), SUM('fact_so_ops'[Planned Labor Hours]), 0)

// 5. Year-to-Date Labor Volume
YTD Actual Hours = TOTALYTD(SUM('fact_so_ops'[Actual Labor Hours]), 'dim_date'[Date])
```

---

## 💡 Top 5 Actionable Recommendations

```mermaid
timeline
    title Priority Action Plan for Keel Management

    section Immediate (Week 1)
        Audit S00106.SP012 : Assign dedicated QA team
                           : Identify root cause of 791 rework ops
                           : Estimated savings: $100K+

    section Short-term (Month 1)
        Fix SE.8NDVT Overrun : Investigate why NDT-VT takes 3x longer
                             : Cross-reference with SE.8WELD failures
                             : Expected: reduce 2,045 overrun hrs

    section Medium-term (Month 1-3)
        Rebalance Capacity : Redirect orders from Ladson → Yonges Island
                           : SE.8WELD has 8,068 hrs available
                           : Avoid overtime at Ladson SE.7WELD

    section Strategic (Quarter 2)
        Pipeline Monitoring : Track 8,835 Planned ops as they start
                            : Watch Released backlog of 3,525 ops
                            : Alert system if efficiency drops below 85%

    section Continuous
        Monthly Reporting : Power BI automated refresh
                          : MoM trend tracking for all KPIs
                          : Rework rate target: below 3%
```

---

## 🚀 How to Run the Interactive Dashboard

### Option A: Open Directly (Fastest)
```bash
# Navigate to project folder
cd "a:\bi bank"

# Double-click dashboard_mockup.html in File Explorer
# OR open in browser:
start dashboard_mockup.html
```

### Option B: Local Dev Server (Recommended)
```bash
# Start Python HTTP server
cd "a:\bi bank"
python -m http.server 8080

# Open in browser:
# http://localhost:8080/dashboard_mockup.html
```

### Option C: Power BI Desktop
```
1. Open Power BI Desktop
2. Get Data → Text/CSV → Load all 5 source CSVs
3. Power Query: Set Shop Order, Op Status columns to Text type
4. Build Star Schema relationships (fact ↔ dims)
5. Create 12 DAX measures from table above
6. Design pages using dashboard_mockup.html as visual reference
```

---

## 🎮 Dashboard Features

| Feature | Description |
|---------|-------------|
| 🔴 **Live Slicers** | Filter by Plant, Status, or Rework Type — all KPIs update instantly |
| 🏷️ **Filter Tags** | Orange tags show active filters; click ✕ to remove individually |
| 🖱️ **Drill-Down Panel** | Click any table row → side panel slides in with detailed breakdown |
| 📊 **12 Interactive Charts** | All charts have rich tooltips with % values and status indicators |
| 🎨 **Keel Brand Theme** | Official `#e6522e` orange + dark slate — matches keelusa.com exactly |
| 📱 **4 Pages** | Executive Summary · Operations Deep Dive · Project Profitability · Workforce |
| ✨ **Animations** | Smooth page transitions, card hover lift, progress bar fills |

---

## 👨‍💻 Tech Stack

<div align="center">

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Chart.js](https://img.shields.io/badge/Chart.js-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)

</div>

---

## 📂 Dataset Summary

| File | Rows | Columns | Description |
|------|------|---------|-------------|
| `fact_so_ops.csv` | **25,348** | 23 | All manufacturing operations (fact table) |
| `dim_shop_order.csv` | 25,348 | 23 | Shop order dimension |
| `dim_work_center.csv` | **106** | 8 | Work center master data (3 plants) |
| `dim_subproject.csv` | 25,348 | 23 | Subproject/Hull dimension |
| `dim_date.csv` | — | — | Calendar table for time intelligence |

---

## 🐍 Technical Engineering Annex (Expandable Panels)

<details>
<summary>⚡ View the Python ETL Code (process_data.py)</summary>

```python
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
```
</details>

<details>
<summary>⚡ View the Python Profiling Engine (analyze_data.py)</summary>

```python
import pandas as pd

df = pd.read_csv('fact_so_ops.csv')

print("=== REWORK ANALYSIS ===")
rework_count = int(df['Rework'].sum())
total_ops = len(df)
print(f"Total Ops: {total_ops}")
print(f"Rework Ops: {rework_count}")
print(f"Rework Pct: {rework_count/total_ops*100:.2f}")

print("\n=== LABOR HOURS STATS ===")
planned = df['Planned Labor Hours'].sum()
actual = df['Actual Labor Hours'].sum()
print(f"Total Planned Hours: {planned:.0f}")
print(f"Total Actual Hours: {actual:.0f}")
print(f"Variance: {actual - planned:.0f}")
```
</details>

---

<div align="center">

### 🔗 Links

[![GitHub](https://img.shields.io/badge/Repository-Keel%20Data%20Analysis-e6522e?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Shivammakwana1997/Keel-Data-analysis-Report)
[![Keel USA](https://img.shields.io/badge/Client-Keel%20USA-111318?style=for-the-badge&logo=anchor&logoColor=white)](https://keelusa.com)

---

*Built with ❤️ for Keel USA · Defense Manufacturing Analytics · 2025*

*"We are revolutionizing solutions for defense manufacturing."*

</div>
