from sklearn.datasets import load_iris
import pandas as pd

# Load dataset
iris = load_iris()

# Convert to DataFrame
df = pd.DataFrame(
    iris.data,
    columns=iris.feature_names
)

# Add target column
df["species"] = iris.target

# Show first 5 rows
print(df.head())

# Save as CSV
df.to_csv("iris_dataset.csv", index=False)

print("Dataset saved successfully!")