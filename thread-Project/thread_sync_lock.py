# -*- coding: utf-8 -*-
# @Time    : 2021/2/19 10:57
# @Author  : 海绵宝宝cory！！
# @FileName: thread_no_lock.py
# @Software: PyCharm
# @Description: 加互斥锁 acquire release

import  time,threading
num = 0
lock = threading.Lock()
def task_thread(n):
    global  num
    #获取锁，用于线程同步
    lock.acquire()
    for i in range(10000):
        num = num + i
        num = num - i
    #释放锁，开启下一个线程
    lock.release()
t1 = threading.Thread(target=task_thread,args=(6,))
t2 = threading.Thread(target=task_thread,args=(17,))
t3 = threading.Thread(target=task_thread,args=(11,))
t1.start()
t2.start()
t3.start()
t1.join()
t2.join()
t3.join()
print(num)