# -*- coding: utf-8 -*-
# @Time    : 2021/2/7 15:06
# @Author  : 海绵宝宝cory！！
# @FileName: iomjx_multi_thred.py
# @Software: PyCharm
# @Description: io密集型任务
from  threading import  Thread
from multiprocessing import Process
import os,time

def work():
    time.sleep(3)
    print("====>",file=open("Readme.txt","w"))

if __name__ == '__main__':
    l = []
    print("本机为"+ str(os.cpu_count()),"核 CPU")
    start_time= time.time()
    for i in range(400):
        p = Process(target=work)
        l.append(p)
        p.start()
    for p in l:
        p.join()
    stop_time = time.time()
    print("I/O 密集型任务，多进程耗时 %s" %(stop_time - start_time ))