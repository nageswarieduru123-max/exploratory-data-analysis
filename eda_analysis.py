import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("sample_dataset.csv")

# Display first 5 rows
print(df.head())

# Summary statistics
print(df.describe())

# Check missing values
print(df.isnull().sum())

# Correlation matrix
print(df.corr(numeric_only=True))

# Histogram
df.hist(figsize=(8, 6))
plt.show()

# Correlation heatmap
plt.figure(figsize=(6, 4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.show()
