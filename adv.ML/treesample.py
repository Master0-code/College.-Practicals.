import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split


from sklearn.tree import DecisionTreeClassifier
from sklearn import tree as tr

df=pd.read_csv("student_result.csv")

X=df[["StudyHrs","SleepHrs","Attendence"]]

Y=df["result"]

X_train, X_test, Y_train, Y_test=train_test_split(X,Y, test_size=0.2, random_state=100)

treeCLF=DecisionTreeClassifier(criterion="entropy",max_depth=3)

treeCLF=treeCLF.fit(X,Y)

tr.plot_tree(treeCLF,feature_names=X.columns)
plt.show()
