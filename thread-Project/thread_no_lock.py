# -*- coding: utf-8 -*-
# @Time    : 2021/2/19 10:57
# @Author  : 海绵宝宝cory！！
# @FileName: thread_no_lock.py
# @Software: PyCharm
# @Description: 互斥锁对多个线程进行同步，限制当一个线程正在访问数据时，其他的只能等待

import  time,threading
num = 100
def task_thread(n):
    global  num
    for i in range(10000):
        num = num + i
        num = num - i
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