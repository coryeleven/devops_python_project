# -*- coding: utf-8 -*-
# @Time    : 20
# 21/4/14 11:25
# @Author  : 海绵宝宝cory！！
# @FileName: my_first_celery.py
# @Software: PyCharm
# @Description:

from celery import Celery
import time
import socket

app = Celery('tasks',broker='redis://:Cory%23123@8.136.2.245:6379/0',backend='redis://:Cory%23123@8.136.2.245:6379/0')

def get_host_ip():
    """
    查询本机ip地址
    :return:
    """
    try:
        s = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
        s.connect(('8.8.8.8',80))
        ip = s.getsockname()[0]
    finally:
        s.close()
    return ip

@app.task

def add(x,y):
    time.sleep(3)
    s = x + y
    print("主机IP {}: x + y = {}".format(get_host_ip(),s))
    return  s

if __name__ == '__main__':
    # app.start()
    print(get_host_ip())
    print("Start Task ...")
    result = add.delay(2,8)
    print("result:" + str(result))
    print("End Tash ...")
    # print(result.get())
    # print(result.successful())