# -*- coding: utf-8 -*-
# @Time    : 2021/2/7 14:55
# @Author  : 海绵宝宝cory！！
# @FileName: jsmjx_multi_thread.py
# @Software: PyCharm
# @Description: 多线程执行

from  threading import  Thread
import  time,os

def work():
    res = 0
    for i in range(10000):
        res *=2


if __name__ == '__main__':
    l = []
    print("本机为"+ str(os.cpu_count()),"核 CPU")
    start_time= time.time()
    for i in range(1,8):
        p =Thread(target=work)
        l.append(p)
        p.start()
    for p in l:
        p.join()
    stop_time = time.time()
    print("计算密集型任务，多线程耗时 %s" %(stop_time - start_time ))

