# -*- coding: utf-8 -*-
# @Time    : 2021/6/1 10:19 下午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : scatter_square.py
# @Software : PyCharm
import  matplotlib.pyplot as plt

# 实参s 设置绘制图形的点的尺寸
x_values= [1,2,3,4,5]
y_values= [1,4,9,16,25]
plt.scatter(x_values,y_values,s=30)

#设置图表标题并给坐标轴加上标签
plt.title('Square Numbers',fontsize=24)
plt.xlabel('Values',fontsize=14)
plt.ylabel('Square of Values',fontsize=14)

# 设置刻度标记的大小
plt.tick_params(axis='both',which='major',labelsize=14)
plt.show()
