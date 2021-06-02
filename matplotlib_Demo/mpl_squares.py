# -*- coding: utf-8 -*-
# @Time    : 2021/6/1 6:12 下午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : mpl_squares.py
# @Software : PyCharm


import matplotlib.pyplot as plt
input_values = [1,2,3,4,5,6,7]
squares = [1,4,9,16,25,36,47]

#列表传递给函数plot()
plt.plot(input_values,squares,linewidth=2)

#设置图表标题，并给坐标轴加上标签
plt.title('Square Numbers',fontsize=10)
#xlalbe ylaobel 为每条轴设置标题
plt.xlabel('Value',fontsize=10)
plt.ylabel('Square of Value',fontsize=10)

#both x,y 轴刻度字号大小都受影响
plt.tick_params(axis='both',labelsize=10)
#plt show 打开matplotlib 查看器
plt.show()

