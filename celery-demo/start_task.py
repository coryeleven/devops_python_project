# -*- coding: utf-8 -*-
# @Time    : 2021/4/15 14:40
# @Author  : 海绵宝宝cory！！
# @FileName: start_task.py
# @Software: PyCharm
# @Description:
from my_first_celery import add
import time

result = add.delay(12,12)

while not  result.ready():
    print(time.strftime("%H:%M:%S"))
    time.sleep(1)

print(result.get())
print(result.successful())

