# -*- coding: utf-8 -*-
# @Time    : 2021/1/19 16:32
# @Author  : 海绵宝宝cory！！
# @FileName: demo.py
# @Software: PyCharm
#codeing gbk

import matplotlib.pyplot as plt
import numpy as np

#线型图
x = np.arange(1,6)
y = 2 * x

plt.title('Line Graph')
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.plot(x,y)
plt.show()

#条形图
x1 = [1,3,5]
x2 = [2,4,6]
y1 = [1,2,3]
y2 = [3,2,1]

plt.bar(x1,y1,facecolor='#9999ff',edgecolor='r')
plt.bar(x2,y2,facecolor='c',edgecolor='k')

plt.title("Title")
plt.xlabel('x axis')
plt.ylabel('y axis')
plt.show()

