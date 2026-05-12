import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('Titanic Dataset.csv')

data.head()
print(data.head())

mean_age = np.mean(data['Age'])
print("Mean Age of the passengers is -",mean_age)

mean_fare = np.mean(data['Fare'])
print("Mean Fare of the passengers is -",mean_fare)