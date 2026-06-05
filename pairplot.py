import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("car_data.csv")

sns.pairplot(
    df[['Selling_Price',
        'Present_Price',
        'Driven_kms',
        'Year']]
)

plt.show()