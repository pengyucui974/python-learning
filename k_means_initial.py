import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#读取数据
data=pd.read_csv("kmeans_practice.csv")
X=data[["x1","x2"]].to_numpy()

#原始点绘图
def kmeans_scatter(data):
    plt.scatter(data[:,0],data[:,1])
    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.axis("equal")
    plt.show()

#选择初始中心
size_center=3
centers_num=np.random.randint(0,240,size=size_center)
centers=X[centers_num]

# 计算平方距离
distance = np.zeros((X.shape[0], size_center))

iteration=0
while iteration<100:
    iteration += 1

    #基于中心位置分组
    for i in range(size_center):
        distance[:,i]=((X-centers[i].reshape(1,-1))**2).sum(axis=1)
    X_index=np.argmin(distance,axis=1)
    loss = ((X - centers[X_index]) ** 2).sum()
    print(f"第 {iteration} 轮：J={loss:.6f}")

    #保留初始中心位置，方便计算移动距离
    init_centers=centers.copy()

    #寻找新中心
    for i in range(size_center):
        if len(X[X_index==i])!=0:
            centers[i]=X[X_index==i].mean(axis=0)

    # 判断循环是否终止
    move_distance=((centers-init_centers)**2).sum()

    if move_distance<0.00001:
        break

#最后一次分组
for i in range(size_center):
    distance[:, i] = ((X - centers[i].reshape(1, -1)) ** 2).sum(axis=1)
X = np.column_stack((X, np.argmin(distance, axis=1)))

#分组绘图
colors=["red","blue","green"]
for i in range(size_center):
    plt.scatter(X[X[:,2]==i][:,0],X[X[:,2]==i][:,1],color=colors[i],label=f"{i+1} group")
plt.legend()
plt.xlabel("x1")
plt.ylabel("x2")
plt.axis("equal")
plt.show()
