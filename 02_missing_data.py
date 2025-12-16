import pandas as pd
import missingno as msno
import matplotlib.pyplot as plt


df = pd.read_csv('train.csv') # LINE 4: Load again

# LINE 5: Create visual "missing map"
plt.figure(figsize=(12,6))   # Makes big canvas (width,height)
msno.matrix(df)              # White=missing, Black=has data
plt.title("🔍 Age(177 missing) + Cabin(687 missing)")
plt.savefig('plots/01_missing.png', dpi=300)  # SAVE high-res image
plt.show()                   # Display plot

print("✅ Age missing:", df['Age'].isnull().sum())
print("✅ Cabin missing:", df['Cabin'].isnull().sum())