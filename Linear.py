import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
# Download and prepare the data
data_root ="https://github.com/ageron/data/raw/main/"
lifesat = pd.read_csv(data_root + "lifesat/lifesat.csv")
X = lifesat[["GDP per capita (USD)"]].values
y = lifesat[["Life satisfaction"]].values

model = LinearRegression()
model.fit(X, y)


X_new = [[37_655.2]] # Cyprus' GDP per capita in 2020
print(model.predict(X_new))