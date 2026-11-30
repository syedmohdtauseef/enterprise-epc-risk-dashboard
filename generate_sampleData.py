import pandas as pd
import random

records = []

project_types = [
    "Refinery",
    "Pipeline",
    "Tank Farm",
    "Petrochemical",
    "LNG Plant",
    "Gas Processing",
    "Offshore Platform",
    "Storage Terminal",
    "Compressor Station",
    "Power Plant"
]

for i in range(1, 501):

    project_name = f"{random.choice(project_types)}_{i}"

    planned_progress = random.randint(40, 100)

    progress_gap = random.randint(0, 35)

    actual_progress = max(
        planned_progress - progress_gap,
        0
    )

    open_rfi = random.randint(0, 30)

    vendor_delay = random.randint(0, 1)

    material_delay = random.randint(0, 1)

    manpower_available = random.randint(50, 100)

    cost_variance = random.randint(0, 20)

    score = 0

    if actual_progress < planned_progress - 20:
        score += 3

    elif actual_progress < planned_progress - 10:
        score += 2

    if open_rfi > 20:
        score += 2

    elif open_rfi > 10:
        score += 1

    if vendor_delay == 1:
        score += 2

    if material_delay == 1:
        score += 2

    if manpower_available < 65:
        score += 2

    elif manpower_available < 80:
        score += 1

    if cost_variance > 12:
        score += 2

    elif cost_variance > 6:
        score += 1

    if score >= 8:
        risk = "High"

    elif score >= 4:
        risk = "Medium"

    else:
        risk = "Low"

    records.append([
        project_name,
        planned_progress,
        actual_progress,
        open_rfi,
        vendor_delay,
        material_delay,
        manpower_available,
        cost_variance,
        risk
    ])

df = pd.DataFrame(
    records,
    columns=[
        "ProjectName",
        "PlannedProgress",
        "ActualProgress",
        "OpenRFI",
        "VendorDelay",
        "MaterialDelay",
        "ManpowerAvailable",
        "CostVariance",
        "RiskLevel"
    ]
)

df.to_csv(
    "project_risk_data_500.csv",
    index=False
)

print(df.head())
print("\nRows Generated:", len(df))