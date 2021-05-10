# -*- coding: utf-8 -*-
# @Time    : 2021/4/15 14:40
# @Author  : 海绵宝宝cory！！
# @FileName: start_task.py
# @Software: PyCharm
# @Description:
from my_first_celery import add
import time

# result = add.dealy(12,12)
# while not result.ready():
#     print(time.strftime("%H:%M:%S"))
#     time.sleep(2)
#
# print(result.get())
# print(result.successful())

if __name__ == '__main__':
    print("Start Task ...")
    result =add.delay(10,10)
    print("result:",str(result))
    print("result_id:",result.id)
    print("result:",result.get())
    print("End Task ...")