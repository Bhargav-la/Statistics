import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv('Titanic Dataset.csv')
data.head(5)
print(data.head(5))
data.dtypes
print(data.dtypes)
data.isnull().sum()
print(data.isnull().sum())
