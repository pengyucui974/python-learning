import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

#读取数据
data=pd.read_csv("kmeans_practice.csv")
X=data[["x1","x2"]].to_numpy()

#创建模型
model=KMeans(
    n_clusters=3,    #分成三组
    init="k-means++", #自动选择较合适的初始中心
    n_init=10,    #使用10组初始中心分别训练，保留损失最小值
    max_iter=100, #迭代次数
    random_state=42 #固定随机性，方便重复试验
)

labels=model.fit_predict(X)

print("聚类中心:\n",model.cluster_centers_)
print("最终损失:\n",model.inertia_)
print("迭代次数:\n",model.n_iter_)

# 绘制聚类结果
colors = ["red", "blue", "green"]

for i in range(3):
    plt.scatter(
        X[labels == i, 0],
        X[labels == i, 1],
        color=colors[i],
        label=f"{i + 1} group"
    )

# 标出聚类中心
centers = model.cluster_centers_
plt.scatter(
    centers[:, 0],
    centers[:, 1],
    color="black",
    marker="X",
    s=180,
    label="Centers"
)

plt.xlabel("x1")
plt.ylabel("x2")
plt.axis("equal")
plt.legend()
plt.show()