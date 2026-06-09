import pandas as pd

df = pd.read_csv("iris_dataset.csv")

print("Dataset Shape:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows Before:")
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

print("\nDuplicate Rows After:")
print(df.duplicated().sum())

print("\nNew Dataset Shape:")
print(df.shape)