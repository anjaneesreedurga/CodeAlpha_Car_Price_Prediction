import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("car_data.csv")

# Select only numeric columns
numeric_df = df.select_dtypes(include=['number'])

# Create heatmap
plt.figure(figsize=(10,8))
sns.heatmap(numeric_df.corr(), annot=True)

plt.title("Correlation Heatmap")
plt.show()