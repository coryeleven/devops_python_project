# -*- coding: utf-8 -*-
# @Time    : 2021/2/7 17:21
# @Author  : 海绵宝宝cory！！
# @FileName: multi_thread_2.py
# @Software: PyCharm
# @Description: 自定义MyThread 类继承自threading.Thread，并重写了__init__ 和 run方法

import threading,time
class MyThread(threading.Thread):
    def __init__(self,counter):
        super().__init__()
        self.counter = counter

    def run(self):
        print("线程名称:" + str(threading.current_thread().name) + "参数：" + str(self.counter) + "开始时间：" + time.strftime(
            "%Y-%m-%d %H:%M:%S"))
        counter = self.counter
        while counter:
            time.sleep(3)
            counter -= 1
        print("线程名称:" + str(threading.current_thread().name) + "参数：" + str(self.counter) + "开始时间：" + time.strftime(
                "%Y-%m-%d %H:%M:%S"))
if __name__ == '__main__':
    print("主线程开始时间：" + str(time.strftime("%Y-%m-%d %H:%M:%S")))
    #初始化实列，传递不同得参数
    t1 = MyThread(3)
    t2 = MyThread(2)
    t3 = MyThread(1)
    #开启三个线程
    t1.start()
    t2.start()
    t3.start()
    #等待运行结束，阻塞主线程
    t1.join()
    t2.join()
    t3.join()
    print("主线程结束时间：" + str(time.strftime("%Y-%m-%d %H:%M:%S")))