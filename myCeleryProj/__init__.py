# -*- coding: utf-8 -*-
# @Time    : 2021/4/17 0:10
# @Author  : 海绵宝宝cory！！
# @FileName: __init__.py.py
# @Software: PyCharm
# @Description:
# from myCeleryProj.tasks import  *

import datetime
import time

# app.delay(12.12)
# taskA.delay()
# taskB.delay()


# 现在的时间
# timeStamp = time.time()
# timeArray = time.localtime(timeStamp)
# print(time.time())
# print(time.localtime())
# print(time.localtime(timeStamp))
#
# otherStyle = time.strftime("%Y-%m-%d %H:%M:%S",timeArray)
# print(otherStyle)

n_days = datetime.datetime.now() + datetime.timedelta(days=1)


timeStamp = n_days.strftime("%Y-%m-%d %H:%M:%S")
print(n_days.timestamp())
print(int(time.time()))