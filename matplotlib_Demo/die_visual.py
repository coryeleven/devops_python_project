# -*- coding: utf-8 -*-
# @Time    : 2021/6/2 3:42 下午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : die_visual.py
# @Software : PyCharm
import pygal

from die import  Die
from matplotlib import pyplot as plt

#创建die实例，数字默认值为6
die = Die()

#声明一个列表，用来存储掷骰子的结果
results = []
for roll_num  in range(100):
    result = die.roll()
    results.append(result)
print(results)


frequencies = []
"""取出 resluts 列表中 每种点数出现的次数，（掷骰子的点数是1-6，所以用来一个range 来随机生成1-6的数字）"""
for values in range(1,die.num_sides+1):
    # 使用count来统计每种点数的出现的次数
    frequencie = results.count(values)
    frequencies.append(frequencie)
print(frequencies)


"""绘制直方图，调整x轴，y轴和数据系列标签"""
hist = pygal.Bar()

hist.title = 'Result of rolling one D6 1000 times'
hist.x_labels = [1,2,3,4,5,6]
hist.y_title = 'Frequncy of Result'
hist.x_title = 'Result'

#使用add 将frequencies 的列表值添加到图表中
hist.add('D6',frequencies)
#保存渲染成一个svg文件
hist.render_to_file('die_visual.svg')
