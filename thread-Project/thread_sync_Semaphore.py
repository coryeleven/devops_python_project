# -*- coding: utf-8 -*-
# @Time    : 2021/2/22 10:45
# @Author  : 海绵宝宝cory！！
# @FileName: thread_sync_Semaphore.py
# @Software: PyCharm
# @Description: 多线程同步之Semaphore
import threading,time

#同事只办理5个人的业务
semaphore = threading.BoundedSemaphore(5)

def yewubanli(name):
    #获取锁，用于线程同步
    semaphore.acquire()
    time.sleep(3)
    print(f"{time.strftime('%Y-%m-%d %H:%M:%S')}  {name} 正在办理业务")
    #释放锁，开启下一个线程
    semaphore.release()

thread_list = []
for i in range(12):
    #args 构造方法 ， i传递给 yewubanli 函数的name i = name
    t = threading.Thread(target=yewubanli,args=(i,))
    thread_list.append(t)
for thread in thread_list:
    thread.start()
for thread in thread_list:
    thread.join()


