#employee dataset analysis

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

d = {
    "employee_id": list(range(201,216)),
    "experience":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],
    "training_hours":[1,2,3,4,5,6,7,8,9,None,11,12,13,14,15],
    "performance_score": [10,20,30,40,50,60,70,80,None,100,110,120,130,140,150],
    "salary":[10000,20000,30000,40000,50000,None,70000,80000,90000,100000,110000,120000,130000,140000,150000],
    "promotion": ["no","yes","no","yes","no",
                 "no","yes","no","yes","no",
                 "no","yes","no","yes","no"]
    }

df = pd.DataFrame(d)
print("data is below")
print(df)

promo_count= df["promotion"].value_counts()
print("total promotion")
print(promo_count)

#chart thing
promo_count.plot(kind="bar",color="grey")

plt.title("total promo")
plt.xlabel("promotions")
plt.ylabel("number of EMPs")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()



#q2 bivariate thing

c = df["experience"].corr(df["performance_score"])

print("correlation?", round(c,3))

#graphing it
plt.scatter(df["experience"], df["performance_score"])

plt.title("Exp vs score")
plt.xlabel("exp")
plt.ylabel("score")
plt.grid(True)
plt.tight_layout()
plt.show

#q3 multi thing

col= [
    "experience",
    "training_hours",
    "performance_score",
    "salary"
]

c1= df[col].corr()

print("metrix")
print(c1)

sns.heatmap(

    c1,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
    
)

plt.title("matrix heatmap")
plt.tight_layout()
plt.show()


# missing and cleaning
print("before")
print(df[["training_hours","salary"]].isnull().sum())
df["training_hours"] = df["training_hours"].fillna(df["training_hours"].mean())

df["salary"] = df["salary"].fillna(df["salary"].mean())
print("after")
print(df[["training_hours","salary"]].isnull().sum())
print("this is updated data")
print(df)

#q5 now... quitlers thing using IQR

q1 = df["salary"].quantile(0.25)
q3 = df["salary"].quantile(0.75)

iqr = q3 - q1

ll = q1 - 1.5 * iqr
up = q3 - 1.5 * iqr
print("q1=",q1)
print("q3=",q3)
print("iqr=",iqr)
print("ll=",ll)
print("up=",up)

ot = df[(df["salary"] > ll) | 
        (df["salary"] > up)]

print("this is outliers")
print(ot)

sns.boxplot(x=df["salary"])
plt.title("Salary vs outlier?")
plt.tight_layout()
plt.show

df = df[
    (df["salary"] >= ll) &
    (df["salary"] <= up)
]

print("\nDataset After Removing Outliers:")
print(df)
print("Remaining Employees:", len(df))



print("q after all q2 acutal one")

# Simple Linear Regression

import numpy as np
from sklearn.linear_model import LinearRegression

study_hours = np.array([1, 2, 3, 4, 5, 6, 7, 8]).reshape(-1, 1)
marks = np.array([35, 40, 45, 50, 55, 60, 65, 70])

model = LinearRegression()

model.fit(study_hours, marks)

predicted_marks = model.predict(np.array([[9]]))

print("Predicted Marks for 9 Hours:", predicted_marks[0])
print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)
