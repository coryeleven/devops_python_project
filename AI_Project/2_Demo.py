# -*- coding: utf-8 -*-
# @Time    : 2021/2/22 16:05
# @Author  : 海绵宝宝cory！！
# @FileName: 2_Demo.py
# @Software: PyCharm
# @Description:
import  numpy
import  matplotlib.pyplot as plt
from scipy import stats
#生成250个 平均值5.0 标准差 1.0
# x = numpy.random.uniform(0.0,5.0,10000)

#生成100000个 平均值5.0 标准差 1.0
# x = numpy.random.normal(5.0,1.0,100000)
# print(x)
# print(len(x))

#x 轴坐标为5
# plt.hist(x,100)

#散点图
# x = [5,7,8,7,2,17,2,9,4,11,12,9,6]
# y = [99,86,87,88,111,86,103,87,94,78,77,85,86]
#
# #第一个数组的平均值设置为 5.0，标准差为 1.0。
# x = numpy.random.normal(5.0, 1.0, 1000)
# #第二个数组的平均值设置为 10.0，标准差为 2.0
# y = numpy.random.normal(10.0, 2.0, 1000)



#线性回归


x = [5,7,8,7,2,17,2,9,4,11,12,9,6]
y = [99,86,87,88,111,86,103,87,94,78,77,85,86]

#执行一个方法，该方法返回线性回归的一些重要键值：
slope,intercept,r,p,std_err = stats.linregress(x,y)

#创建一个使用 slope 和 intercept 值的函数返回新值。这个新值表示相应的 x 值将在 y 轴上放置的位置：
def myfunc(x):
    return slope*2 + intercept
#通过函数运行 x 数组的每个值。这将产生一个新的数组，其中的 y 轴具有新值：
mymodel = list(map(myfunc, x))

plt.scatter(x, y)
plt.plot(x, mymodel)
plt.show()

#珠海 横琴



