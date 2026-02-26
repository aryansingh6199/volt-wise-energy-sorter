# ⚡ Volt-Wise – Renewable Energy Sorter

## 📌 Overview

Volt-Wise is an algorithm-based smart grid optimization system that prioritizes power plant activation based on economic and environmental factors.

The system ranks energy sources using multi-criteria sorting and a custom Merge Sort implementation to ensure efficient dispatch decisions aligned with **SDG 7 – Affordable and Clean Energy**.

---

## 🎯 Problem Statement

Modern power grids operate with a mixed energy matrix including:

- Solar
- Wind
- Hydro
- Coal
- Gas

The challenge is to determine:
- Which power plant should be activated first?
- How to balance cost efficiency with environmental sustainability?
- How to ensure renewable sources are prioritized?

Volt-Wise solves this using a weighted ranking system and efficient sorting algorithms.

---

## 🧠 Core Features

- Multi-criteria ranking (Cost, Carbon Footprint, Efficiency)
- Fossil fuel penalty mechanism
- Custom Merge Sort implementation (O(n log n))
- Performance benchmarking vs Python built-in Timsort
- Scatter plot visualization (Cost vs Carbon)
- Synthetic dataset generation (1000 power plants)

---

## ⚙️ Scoring Formula

Final Score =  

(cost × 100)  
+ carbon footprint  
+ fossil fuel penalty  
– (efficiency × 50)

### Interpretation:
- Lower cost → Higher priority  
- Lower carbon footprint → Higher priority  
- Higher efficiency → Higher priority  
- Coal & Gas → Heavy penalty  

---

## 🏗 Project Structure
volt_wise_energy_saver/
│
├── data/
│ └── power_plants.csv
│
├── output/
│ ├── grid_priority_list.csv
│ └── cost_vs_carbon.png
│
├── src/
│ ├── generate_dataset.py
│ ├── visualize.py
│ └── main.py
│
└── README.md

---

## 🚀 How to Run

### 1️⃣ Install Dependencies

```bash
pip install pandas numpy matplotlib seaborn

2️⃣ Generate Dataset

python src/generate_dataset.py

3️⃣ Run Optimization Engine

python main.py

4️⃣ Generate Visualization

python src/visualize.py

📊 Visualization Output

The scatter plot clearly shows:

Renewable sources clustered at low carbon values

Fossil fuels at high carbon levels

Optimized prioritization toward sustainable energy

📈 Performance Comparison

The project compares:

Python Built-in Sort (Timsort)

Custom Merge Sort (Manual Implementation)

This demonstrates algorithmic understanding and scalability analysis.

🌍 Impact

Volt-Wise demonstrates how algorithm efficiency and sustainability principles can work together to:

Optimize grid dispatch decisions

Reduce environmental impact

Support clean energy transition

🔮 Future Improvements

Dynamic weight tuning

Real-time dispatch simulation

Web-based dashboard interface

API integration for smart grid systems

👤 Author

Aryan Singh
B.Tech Student