import numpy as np
import matplotlib.pyplot as plt
import random

rng = np.random.default_rng(42)

X1 = rng.multivariate_normal(
    mean=[-3, 0],
    cov=[[1.2, 0.8],
         [0.8, 1.0]],
    size=120
)

X2 = rng.multivariate_normal(
    mean=[0, 3],
    cov=[[1.0, -0.6],
         [-0.6, 0.8]],
    size=150
)

X3 = rng.multivariate_normal(
    mean=[3, -1],
    cov=[[0.5, 0.0],
         [0.0, 1.5]],
    size=90
)

X = np.concatenate((X1, X2, X3), axis=0)
X = X[rng.permutation(len(X))]

def plot_EM_GMM():
    plt.scatter(X[:, 0], X[:, 1], s=20)
    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.axis("equal")
    plt.show()

#初始化参数
init_mean=[]
for i in range(3):
    value = random.randint(0, X.shape[0])
    if value in init_mean:
        value = random.randint(0, X.shape[0])
    init_mean.append(value)



