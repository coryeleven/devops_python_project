# -*- coding: utf-8 -*-
# @Time    : 2021/6/2 4:08 下午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : dice_visual.py
# @Software : PyCharm
import pygal

from die  import Die

#创建两个 D6骰子对象
die_1 = Die()
die_2 = Die(10)

#声明一个列表，用来存储掷骰子的结果
results = []
for roll_num in range(10000):
    #计算每次的总点数
    result = die_1.roll() + die_2.roll()
    results.append(result)


"""取出 resluts 列表中 每种点数出现的次数，（掷骰子的点数是1-12，所以用来一个range 来随机生成1-12的数字）"""
frequencies = []
#同时掷两个骰子最大之和
max_result = die_1.num_sides + die_2.num_sides

for values in range(2,max_result + 1):
    #统计每种骰子出现的次数
    frequencie = results.count(values)
    frequencies.append(frequencie)


"""绘制直方图"""
#创建一个hist 对象
hist = pygal.Bar()
hist.title = 'Result of rolling two D6 dict 1000 times'
#x轴的刻度
hist.x_labels  = [2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]
hist.x_title = 'Result'
hist.y_title = 'Frequenct of Result'

#使用add 将frequencies 的列表值添加到图表中
hist.add('D6 + D12',frequencies)
#保存渲染成一个svg文件
hist.render_to_file('dice_visual.svg')
