import numpy as np
import pandas as pd
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeRegressor

from sklearn import tree as tr
import matplotlib.pyplot as plt

#change the "path" to your csv folder
df = pd.read_csv(r"E:\Heesan SYBCA AI\adv.ML\weather.csv")

X=df[["Evaporation","Sunshine"]]

Y=df["Rainfall"]

X_train, X_test, Y_train_, Y_test=train_test_split(X, Y, test_size=0.3, random_state=42)

treeReg=DecisionTreeRegressor(max_depth=5,max_leaf_nodes=10)

treeReg=treeReg.fit(X_train, Y_train_)
Y_pred= treeReg.predict(X_test)

print(Y_pred)
print("MSE", mean_squared_error(Y_test, Y_pred))

tr.plot_tree(treeReg, feature_names=X.columns)

plt.show()