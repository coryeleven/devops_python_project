# -*- coding: utf-8 -*-
# @Time    : 2021/2/7 14:44
# @Author  : 海绵宝宝cory！！
# @FileName: jsmjx_multi_process.py
# @Software: PyCharm
# @Description: 多进程执行
from multiprocessing import Process
import os
import time
def work():
    res = 0
    for i in range(10000):
        res *= 1

if __name__ == '__main__':
    l = []
    print("本机为"+ str(os.cpu_count()),"核 CPU")
    start_time= time.time()
    for i in range(1,8):
        p =Process(target=work) #使用Process 执行功能函数
        l.append(p)
        p.start()
    for p in l:
        p.join()
    stop_time = time.time()
    print("计算密集型任务，多进程耗时 %s" %(stop_time - start_time ))
