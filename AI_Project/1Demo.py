# -*- coding: utf-8 -*-
# @Time    : 2021/2/22 15:24
# @Author  : 海绵宝宝cory！！
# @FileName: 1Demo.py
# @Software: PyCharm
# @Description:
import  numpy


speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]
x = numpy.mean(speed)
y = numpy.median(speed)
sd = numpy.std(speed)
v = numpy.var(speed)

print(len(speed))
print("mean:" + str(x),"中位数:" + str(y),"标准差:" + str(sd),"方差:" + str(v))

ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]
x = numpy.percentile(ages,90)
print("%90 的人是" + str(x) + "岁")