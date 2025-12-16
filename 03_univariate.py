import os
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Ensure 'plots' folder exists
os.makedirs("plots", exist_ok=True)

# Load Titanic data
df = pd.read_csv('train.csv')

# Set a clean style for plots
sns.set_style("whitegrid")

# Create a 2x2 grid of plots
fig, axes = plt.subplots(2, 2, figsize=(12, 8))

# 1) Survived distribution (how many lived/died)
sns.countplot(data=df, x='Survived', ax=axes[0, 0])
axes[0, 0].set_title("Survived (1) vs Died (0)")
axes[0, 0].set_xlabel("Survived")
axes[0, 0].set_ylabel("Passenger count")

# 2) Sex distribution (how many males/females)
sns.countplot(data=df, x='Sex', ax=axes[0, 1])
axes[0, 1].set_title("Gender distribution")

# 3) Age distribution (how ages are spread)
df['Age'].hist(bins=30, ax=axes[1, 0])
axes[1, 0].set_title("Age distribution")
axes[1, 0].set_xlabel("Age")

# 4) Fare distribution (ticket prices)
df['Fare'].hist(bins=30, ax=axes[1, 1])
axes[1, 1].set_title("Fare distribution")
axes[1, 1].set_xlabel("Fare")

plt.tight_layout()
plt.savefig("plots/02_univariate.png", dpi=300, bbox_inches="tight")
plt.show()
