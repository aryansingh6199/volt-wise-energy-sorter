import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/power_plants.csv")

# Create figure
plt.figure(figsize=(10, 6))

# Scatter plot
sns.scatterplot(
    data=df,
    x="cost_per_kwh",
    y="carbon_footprint",
    hue="energy_type",
    palette="Set2"
)

plt.title("Cost vs Carbon Footprint of Power Plants")
plt.xlabel("Cost per kWh")
plt.ylabel("Carbon Footprint")
plt.legend(title="Energy Type")

plt.tight_layout()

# Save image
os.makedirs("output", exist_ok=True)
plt.savefig("output/cost_vs_carbon.png")

plt.show()

print("Visualization generated successfully!")