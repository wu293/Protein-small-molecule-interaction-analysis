import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("/Users/yun/Desktop/prodigy_summary.csv")

# Extract the ΔG 
dg = df["dG_kcal_mol"]

mean_dg = dg.mean()
std_dg = dg.std()

# Set the drawing style
plt.rcParams['font.size'] = 12
plt.figure(figsize=(8, 5))

# Draw a histogram
n, bins, patches = plt.hist(dg, bins=20, color='steelblue', edgecolor='black', alpha=0.7, rwidth=0.9)

# Add mean and standard deviation annotations
plt.axvline(mean_dg, color='red', linestyle='dashed', linewidth=1.5, label=f'Mean = {mean_dg:.2f} kcal/mol')
plt.axvline(mean_dg - std_dg, color='gray', linestyle='dotted', linewidth=1, label=f'Mean ± SD')
plt.axvline(mean_dg + std_dg, color='gray', linestyle='dotted', linewidth=1)

plt.title('Distribution of Predicted Binding Free Energies (ΔG)', fontweight='bold')
plt.xlabel('ΔG (kcal/mol)')
plt.ylabel('Number of Complexes')
plt.legend()
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig('Figure1.png', dpi=300)
plt.show()

print(f"Sample size = {len(dg)}, mean = {mean_dg:.2f} kcal/mol, SD = {std_dg:.3f}")