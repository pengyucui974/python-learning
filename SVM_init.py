import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import random

#读取数据
data=pd.read_csv('svm_linear_practice.csv')
X=data[["x1","x2"]].to_numpy()
y=data["y"].to_numpy()

#原始散点图
def polt_init_scatter():
    plt.scatter(X[:,0],X[:,1],c=y,cmap=plt.cm.Spectral)
    plt.show()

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

#归一化
training_set=(training_set-means_train)/sigmas_train
testing_set=(testing_set-means_train)/sigmas_train

#初始参数
w=np.zeros(2).reshape(-1,1)
b=0
C=0.1
learning_rate=0.001
max_iter=1000
t=0 #t为迭代次数
loss=[]

#训练过程
while t<max_iter:
    t+=1
    f=training_set@w+b
    s=f*(label_train.reshape(-1,1))

    #产生梯度贡献的样本的序号
    s_unsatisfied_index=np.where(s<1)[0]

    #损失函数
    J=0.5*np.square(w).sum()+C*np.maximum(0,1-s[s_unsatisfied_index].reshape(-1,1)).sum()
    loss.append(J)

    #计算梯度
    grad_w=w-C*((training_set[s_unsatisfied_index,:]*(label_train[s_unsatisfied_index].reshape(-1,1))).sum(axis=0)).reshape(-1,1)
    grad_b=(-1)*C*label_train[s_unsatisfied_index].sum()

    #更新参数
    w=w-learning_rate*grad_w
    b=b-learning_rate*grad_b

    #逐渐降低学习率
    learning_rate=0.001/(1+t/100)

#测试
f_test=testing_set@w+b
y_predict=np.where(f_test<0,-1,1)
accuracy=((y_predict.reshape(-1,1))==(label_test.reshape(-1,1))).mean()
print(accuracy)

def draw_loss():
    plt.plot(loss,'r')
    plt.xlabel('Iteration')
    plt.ylabel('Loss')
    plt.show()

if w.ravel()[1]==0:
    x_2_center=(0-b)/(w.ravel()[0])
    x_2_boundary_1=(1-b)/(w.ravel()[0])
    x_2_boundary_0=(-1-b)/(w.ravel()[0])
else:
    x_2_center = (0-w.ravel()[0]*testing_set[:,0]-b)/(w.ravel()[1])
    x_2_boundary_1 = (1-w.ravel()[0]*testing_set[:,0]-b)/(w.ravel()[1])
    x_2_boundary_0 = (-1 - w.ravel()[0] * testing_set[:,0] - b) / (w.ravel()[1])

plt.scatter(testing_set[:,0],testing_set[:,1],c=label_test,cmap=plt.cm.Spectral)
plt.plot(testing_set[:,0],x_2_boundary_1,linewidth=2,label="boundary_1")
plt.plot(testing_set[:,0],x_2_boundary_0,linewidth=2,label="boundary_0")
plt.plot(testing_set[:,0],x_2_center,linewidth=2,label="center")
plt.legend()
plt.xlabel('x1')
plt.ylabel('x2')
plt.show()
