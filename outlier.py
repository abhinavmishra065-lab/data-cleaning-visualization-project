import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("iris_dataset.csv")

sns.boxplot(data=df)

plt.title("Outlier Detection")
plt.show()