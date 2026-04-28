import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

# Load dataset
df = pd.read_csv("ab_test_dataset.csv")

print(df.head())

# Clean group column
df["group"] = df["group"].str.lower().str.strip()

# Convert all names to two groups
df["group"] = df["group"].replace({
    "exp": "experiment",
    "a": "experiment",
    "con": "control"
})

# Check groups
print("\nCleaned Groups:")
print(df["group"].value_counts())

# Split groups
control = df[df["group"] == "control"]
experiment = df[df["group"] == "experiment"]

print("\nSizes")
print("Control:", len(control))
print("Experiment:", len(experiment))

# Conversion rate
control_rate = control["click"].mean()
experiment_rate = experiment["click"].mean()

print("\nConversion Rate")
print("Control:", control_rate)
print("Experiment:", experiment_rate)

# T-Test
t_stat, p_value = ttest_ind(control["click"], experiment["click"])

print("\nT-Test Result")
print("T-statistic:", t_stat)
print("P-value:", p_value)

# Decision
if p_value < 0.05:
    print("\nReject Null Hypothesis")
    print("Experiment performs better")
else:
    print("\nFail to Reject Null Hypothesis")

# Plot
sns.barplot(x="group", y="click", data=df)
plt.title("A/B Testing Conversion Rate")
plt.show()