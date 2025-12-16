import pandas as pd
print("Titanic Loaded!")
df = pd.read_csv('train.csv') #reads csv file

print(f"Shape: {df.shape}")

print(df.head()) #shows top 5 passengers
print(df.info()) 
print("Missing:", df.isnull().sum())
print("✅ STEP 1 COMPLETE!")
