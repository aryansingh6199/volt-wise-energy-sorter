import pandas as pd
import os

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("data/power_plants.csv")

# -----------------------------
# Fossil Fuel Penalty
# -----------------------------
def calculate_penalty(row):
    if row["energy_type"] in ["Coal", "Gas"]:
        return 1000
    return 0

df["penalty"] = df.apply(calculate_penalty, axis=1)

# -----------------------------
# Final Scoring Formula
# -----------------------------
def calculate_final_score(row):
    return (
        row["cost_per_kwh"] * 100 +
        row["carbon_footprint"] +
        row["penalty"] -
        row["efficiency_rating"] * 50
    )

df["final_score"] = df.apply(calculate_final_score, axis=1)

# Convert dataframe to list of dictionaries
records = df.to_dict("records")


# -----------------------------
# Custom Merge Sort
# -----------------------------
def merge_sort(data):
    if len(data) <= 1:
        return data

    mid = len(data) // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])

    return merge(left, right)


def merge(left, right):
    sorted_list = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i]["final_score"] < right[j]["final_score"]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])

    return sorted_list


# Perform custom merge sort
sorted_records = merge_sort(records)

# Convert back to dataframe
final_sorted_df = pd.DataFrame(sorted_records)

# -----------------------------
# Export Result
# -----------------------------
os.makedirs("output", exist_ok=True)
final_sorted_df.to_csv("output/grid_priority_list.csv", index=False)

print("Volt-Wise Grid Priority List Generated Using Custom Merge Sort!")
import time

# Compare Python sort vs Merge Sort

start = time.time()
python_sorted = sorted(records, key=lambda x: x["final_score"])
end = time.time()
print("Python built-in sort time:", end - start)

start = time.time()
merge_sorted = merge_sort(records)
end = time.time()
print("Custom merge sort time:", end - start)