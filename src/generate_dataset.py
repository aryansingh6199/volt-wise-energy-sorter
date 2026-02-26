import pandas as pd
import random
import os

def generate_power_plant_data(num_rows=1000):
    energy_types = ["Solar", "Wind", "Hydro", "Coal", "Gas"]

    data = []

    for i in range(num_rows):
        energy = random.choice(energy_types)

        if energy in ["Solar", "Wind", "Hydro"]:
            cost = round(random.uniform(0.03, 0.07), 3)
            carbon = random.randint(5, 50)
            efficiency = round(random.uniform(0.7, 0.95), 2)
        else:
            cost = round(random.uniform(0.06, 0.12), 3)
            carbon = random.randint(400, 1000)
            efficiency = round(random.uniform(0.3, 0.6), 2)

        operational_cost = round(cost * random.uniform(0.8, 1.2), 3)
        current_output_pct = random.randint(40, 100)

        data.append([
            f"PW_{i:04}",
            energy,
            cost,
            carbon,
            efficiency,
            operational_cost,
            current_output_pct
        ])

    columns = [
        "plant_id",
        "energy_type",
        "cost_per_kwh",
        "carbon_footprint",
        "efficiency_rating",
        "operational_cost",
        "current_output_pct"
    ]

    df = pd.DataFrame(data, columns=columns)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/power_plants.csv", index=False)

    print("Dataset generated successfully!")

if __name__ == "__main__":
    generate_power_plant_data()