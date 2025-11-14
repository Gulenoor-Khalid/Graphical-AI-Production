import pandas as pd
import numpy as np
import pyreadstat
import matplotlib.pyplot as plt

# --- Load NHANES 2021–2023 combined dataset ---
demo, _ = pyreadstat.read_xport("DEMO_L.XPT", encoding="latin1")    # demographics
tchol, _ = pyreadstat.read_xport("TCHOL_L.XPT", encoding="latin1")  # cholesterol

# --- Merge ---
df = pd.merge(demo, tchol, on="SEQN", how="inner")

# --- Keep only 2021–2022 cycle ---
df = df[df["SDDSRVYR"] == 12]

# --- Filter: Males aged 40–60 ---
df = df[(df["RIAGENDR"] == 1) & (df["RIDAGEYR"].between(40, 60))]

# --- Drop missing cholesterol values ---
df = df.dropna(subset=["LBXTC"])

# --- Use NHANES weights ---
weights = df["WTPH2YR"] if "WTPH2YR" in df.columns else np.ones(len(df))

# --- Create histogram bins (50 to 400, step 5) ---
bins = np.arange(50, 405, 5)
labels = bins[:-1]

counts, _ = np.histogram(df["LBXTC"], bins=bins, weights=weights)
percentages = (counts / counts.sum()) * 100

# --- Output CSV ---
out_df = pd.DataFrame({
    "cholesterol_level": labels,
    "population_perc": percentages
})
out_df.to_csv("cholesterol_distribution_males_40_60_2021_2022.csv", index=False)
print("✅ CSV saved: cholesterol_distribution_males_40_60_2021_2022.csv")

# --- Plot ---
plt.figure(figsize=(10, 5))
plt.bar(out_df["cholesterol_level"], out_df["population_perc"], width=5, align='edge', color='skyblue')
plt.xlabel("Total Cholesterol (mg/dL)")
plt.ylabel("Population (%)")
plt.title("Distribution of Total Cholesterol — Males (40–60 years, NHANES 2021–2022)")

# Highlight 184 mg/dL
target = 184
idx = (out_df["cholesterol_level"] - target).abs().idxmin()
target_x = out_df.loc[idx, "cholesterol_level"]
target_y = out_df.loc[idx, "population_perc"]

plt.annotate(
    f"184 mg/dL → {target_y:.2f}%",
    xy=(target_x, target_y),
    xytext=(target_x + 30, max(out_df['population_perc']) * 0.6),
    arrowprops=dict(facecolor='black', arrowstyle='->'),
    bbox=dict(boxstyle="round,pad=0.3", fc="white", alpha=0.8)
)

plt.xlim(50, 400)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()


