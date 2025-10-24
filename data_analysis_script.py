
# Data Cleaning and Analysis Example

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv('data.csv')

# Inspect data
print(df.head())
print(df.info())

# Handle missing values
df = df.drop_duplicates()
df = df.fillna(0)

# Summary stats
print(df.describe())

# Visualize distributions
df.hist(figsize=(10,6))
plt.tight_layout()
plt.savefig('visuals.png')

# Save cleaned dataset
df.to_csv('data_cleaned.csv', index=False)

print("Data cleaning and visualization complete!")
