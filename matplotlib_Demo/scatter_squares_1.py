# -*- coding: utf-8 -*-
# @Time    : 2021/6/1 10:32 下午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : scatter_squares_1.py
# @Software : PyCharm
import  matplotlib.pyplot as plt

x_values = list(range(1,1001))
y_values = [x**2 for x in x_values] # 取x_values的2次方

#数据点的颜色为蓝色点和黑色点，删除数据点的轮廓 edgecolors='none',c='rgb数值'，color map 颜色映射
plt.scatter(x_values,y_values,edgecolors='none',c=y_values,cmap=plt.cm.Reds,s=30)

#设置图表标题并给坐标轴加上标签
plt.title('Square Numbers',fontsize=24)
plt.xlabel('Values',fontsize=14)
plt.ylabel('Square of Values',fontsize=14)

#设置每个坐标轴的取值范围,x轴最小值，最大值，y轴最小值，最大值
plt.axis([0,1100,0,1100000])

#自动保存图表，第一个参数文件名，第二个参数将表中空白的区域截掉
plt.savefig('square_plot_1.png',bbox_inches='tight')


