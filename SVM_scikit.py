import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import random
from sklearn.svm import SVC

#读取数据
data=pd.read_csv('svm_linear_practice.csv')
X=data[["x1","x2"]].to_numpy()
y=data["y"].to_numpy()

#训练集和测试集大小
training_size=80
testing_size=20

#数据按标签划分
X_1=X[y==1]
X_0=X[y==-1]
y_1=y[y==1]
y_0=y[y==-1]

#从各组数据随机抽取训练集和测试机，保证每组抽出的训练集和测试集数量一样
index=random.sample(range(0,X_1.shape[0]),X_1.shape[0])
index_train=index[0:training_size]
index_test=index[training_size:]
X_1_train=X_1[index_train]
X_1_test=X_1[index_test]
y_1_train=y_1[index_train]
y_1_test=y_1[index_test]

#划分训练集和测试集
index=random.sample(range(0,X_0.shape[0]),X_0.shape[0])
index_train=index[0:training_size]
index_test=index[training_size:]
X_0_train=X_0[index_train]
X_0_test=X_0[index_test]
y_0_train=y_0[index_train]
y_0_test=y_0[index_test]

#分别合并训练集和测试集
training_set=np.concatenate((X_1_train,X_0_train),axis=0)
testing_set=np.concatenate((X_1_test,X_0_test),axis=0)
label_train=np.concatenate((y_1_train,y_0_train),axis=0)
label_test=np.concatenate((y_1_test,y_0_test),axis=0)

#分别计算训练集各列的均值和标准差
means_train=np.mean(training_set,axis=0)
sigmas_train=np.std(training_set,axis=0)

#创建线性SVM模型
model = SVC(kernel="linear",C=1.0)

#训练
model.fit(training_set,label_train)

#预测
y_predict=model.predict(testing_set)

#准确率
accuracy=(y_predict==label_test).mean()
print(accuracy)

#提取参数
w=model.coef_.reshape(-1,1)
b=model.intercept_[0]

print(w)
print(b)

print("支持向量数量：", len(model.support_vectors_))