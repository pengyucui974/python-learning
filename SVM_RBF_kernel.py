#数据生成代码
import numpy as np
import matplotlib.pyplot as plt
import random
from sklearn.svm import SVC

rng = np.random.default_rng(42)
n = 150  # 每类150个样本

# 内圈
theta_inner = rng.uniform(0, 2 * np.pi, n)
radius_inner = rng.uniform(0.5, 1.0, n)

X_inner = np.column_stack((
    radius_inner * np.cos(theta_inner),
    radius_inner * np.sin(theta_inner)
))

# 外圈
theta_outer = rng.uniform(0, 2 * np.pi, n)
radius_outer = rng.uniform(1.6, 2.1, n)

X_outer = np.column_stack((
    radius_outer * np.cos(theta_outer),
    radius_outer * np.sin(theta_outer)
))

X = np.concatenate((X_inner, X_outer), axis=0)
y = np.concatenate((-np.ones(n), np.ones(n)))

# 同时打乱特征和标签
index = rng.permutation(len(y))
X = X[index]
y = y[index]

def plot_init():
    plt.scatter(X[:, 0], X[:, 1], c=y,cmap=plt.cm.Spectral)
    plt.xlabel("x1")
    plt.ylabel("x2")
    plt.show()

#划分数据集
#训练集和测试集大小
training_size=90
testing_size=30
validation_size=30

#数据按标签划分
X_1=X[y==1]
X_0=X[y==-1]
y_1=y[y==1]
y_0=y[y==-1]

#从各组数据随机抽取训练集和测试机，保证每组抽出的训练集和测试集数量一样
index=random.sample(range(0,X_1.shape[0]),X_1.shape[0])
index_train=index[0:training_size]
index_validation=index[training_size:training_size+validation_size]
index_test=index[training_size+validation_size:]

X_1_train=X_1[index_train]
X_1_validation=X_1[index_validation]
X_1_test=X_1[index_test]
y_1_train=y_1[index_train]
y_1_validation=y_1[index_validation]
y_1_test=y_1[index_test]

#划分训练集和测试集
index=random.sample(range(0,X_0.shape[0]),X_0.shape[0])
index_train=index[0:training_size]
index_validation=index[training_size:training_size+validation_size]
index_test=index[training_size+validation_size:]
X_0_train=X_0[index_train]
X_0_validation=X_0[index_validation]
X_0_test=X_0[index_test]
y_0_train=y_0[index_train]
y_0_validation=y_0[index_validation]
y_0_test=y_0[index_test]

#分别合并训练集和测试集
training_set=np.concatenate((X_1_train,X_0_train),axis=0)
testing_set=np.concatenate((X_1_test,X_0_test),axis=0)
validation_set=np.concatenate((X_1_validation,X_0_validation),axis=0)
label_train=np.concatenate((y_1_train,y_0_train),axis=0)
label_test=np.concatenate((y_1_test,y_0_test),axis=0)
label_validation=np.concatenate((y_1_validation,y_0_validation),axis=0)

#分别计算训练集各列的均值和标准差
means_train=np.mean(training_set,axis=0)
sigmas_train=np.std(training_set,axis=0)

#归一化
training_set=(training_set-means_train)/sigmas_train
testing_set=(testing_set-means_train)/sigmas_train
validation_set=(validation_set-means_train)/sigmas_train

def try_linear_kernel():
    #尝试线性核
    model=SVC(kernel="linear",C=1.0)
    model.fit(training_set,label_train)
    y_pred_test=model.predict(testing_set)
    accuracy=(y_pred_test==label_test).mean()
    print(accuracy)

    w=model.coef_.reshape(-1,1)
    b=model.intercept_[0]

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

def try_rbf_kernel():
    model=SVC(kernel="rbf",C=1.0,gamma=1)
    model.fit(training_set,label_train)
    #绘图
    #横轴、纵轴分别生成200个坐标
    x1_axis=np.linspace(
        training_set[:,0].min()-0.5,
        training_set[:,0].max()+0.5,
        200
    )
    x2_axis=np.linspace(
        training_set[:,0].min()-0.5,
        training_set[:,0].max()+0.5,
        200
    )
    #将横纵坐标合成二维网格
    xx,yy=np.meshgrid(x1_axis,x2_axis)

    #每个网格点作为一行，组成特征矩阵
    grid_points=np.column_stack((xx.ravel(),yy.ravel()))

    #计算所有网格点的模型打分
    scores=model.decision_function(grid_points)

    #恢复成网格形状
    Z=scores.reshape(xx.shape)

    #绘制分类边界与两条间隔等高线
    lines=plt.contour(
        xx,yy,Z,
        levels=[-1,0,1],
        colors=["gray","black","gray"],
        linestyles=["--","-","--"],

    )
    plt.clabel(lines,inline=True,fontsize=10)

    #圈出训练得到的支持向量
    sv=model.support_vectors_
    plt.scatter(
        sv[:,0],
        sv[:,1],
        s=100,
        facecolors="none",
        edgecolors="black",
        label="support vectors",
    )

    plt.xlabel("x1(standardized)")
    plt.ylabel("x2(standardized)")
    plt.legend()
    plt.axis("equal")
    plt.show()

# try_linear_kernel()
# try_rbf_kernel()