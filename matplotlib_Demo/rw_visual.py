# -*- coding: utf-8 -*-
# @Time    : 2021/6/2 10:51 上午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : rw_visual.py
# @Software : PyCharm
from   matplotlib import  pyplot as plt
from  random_walk import RandomWalk

#创建一个random实例，并将其他的点都给绘制出来
# rw = RandomWalk()
# rw.fill_walk()
#
# #传参 x y
# plt.scatter(rw.x_values,rw.y_values,s=1)
# plt.show()


while True:
    rw = RandomWalk(50000)
    """range 列表"""
    point_number = list(range(rw.num_points))
    rw.fill_walk()

    """设置绘图窗口的尺寸"""
    plt.figure(dpi=128,figsize=(10,6))
    """数据点的颜色为蓝色点和黑色点，删除数据点的轮廓 edgecolors='none',c='rgb数值'，color map 颜色映射"""
    plt.scatter(rw.x_values,rw.y_values,edgecolors='none',c=point_number,cmap=plt.cm.Blues,s=2)

    """绘制起点与终点的位置"""
    plt.scatter(0,0,c='green',s=20)
    plt.scatter(rw.x_values[-1],rw.y_values[-1],c='red',s=20)

    plt.show()

    keep_running = input('Make another walk?(y/n):')
    if keep_running == 'n':
        break