import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import re
from sklearn.svm import SVC


#读取数据并打乱数据
data=pd.read_csv("train.csv")

#性别处理
data["Sex"]= data["Sex"].map({"male":1,"female":0})

#姓名处理
data["Title"]=data["Name"].str.extract(r",\s*([^.]*)\.",expand=False).str.strip()

#标注年龄缺省值
data["AgeMissing"]=data["Age"].isna().astype(int)

#删除不直接使用的列
data=data.drop(columns=["Ticket","Cabin","PassengerId","Name"])

#打乱并划分数据
data=data.sample(frac=1,random_state=42).reset_index(drop=True)

#划分训练集与验证集
training_set_size=int(0.9*len(data))

training_set=data.iloc[:training_set_size].copy()
testing_set=data.iloc[training_set_size:].copy()

#年龄处理-缺省值采用训练集中位数
age_median=training_set["Age"].median() #取中位数
embarked_mode=training_set["Embarked"].mode().iloc[0]
for dataset in[training_set, testing_set]:
    dataset["Age"]=dataset["Age"].fillna(age_median)
    dataset["Embarked"]=dataset["Embarked"].fillna(embarked_mode)

#分离特征与标签
y_training_set=training_set["Survived"].to_numpy()
y_testing_set=testing_set["Survived"].to_numpy()
X_training_set=training_set.drop(columns=["Survived"])
X_testing_set=testing_set.drop(columns=["Survived"])

#对称谓和港口独热编码
X_training_set=pd.get_dummies(X_training_set,columns=["Title","Embarked"],dtype=int)
X_testing_set=pd.get_dummies(X_testing_set,columns=["Title","Embarked"],dtype=int)

#保证验证集和训练集特征数目一样
X_testing_set=X_testing_set.reindex(columns=X_training_set.columns,fill_value=0)

#标准化数据集
X_training_set=X_training_set.to_numpy()
X_testing_set=X_testing_set.to_numpy()

means=X_training_set.mean(axis=0)
stds=X_training_set.std(axis=0)

stds[stds==0]=1

X_training_set=(X_training_set-means)/stds
X_testing_set=(X_testing_set-means)/stds

model=SVC(kernel="rbf",C=10,gamma="scale")

model.fit(X_training_set,y_training_set)

labels=model.predict(X_testing_set)

accuracy_test=model.score(X_testing_set,y_testing_set)
accuracy_train=model.score(X_training_set,y_training_set)

print(f"训练集准确率为: {accuracy_train*100}%")
print(f"验证集准确率为: {accuracy_test*100}%")