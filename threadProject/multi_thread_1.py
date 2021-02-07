# -*- coding: utf-8 -*-
# @Time    : 2021/2/7 16:41
# @Author  : 海绵宝宝cory！！
# @FileName: multi_thread_1.py
# @Software: PyCharm
# @Description: 通过实例化threading.Thread 类得实列，创建线程
import time,threading
def task_thread(counter):
    print("线程名称:" + str(threading.current_thread().name) + "参数：" + str(counter) + "开始时间：" + time.strftime("%Y-%m-%d %H:%M:%S"))
    num = counter
    while num:
        time.sleep(3)
        num -= 1
        print("线程名称:" + str(threading.current_thread().name) + "参数：" + str(counter) + "开始时间：" + time.strftime("%Y-%m-%d %H:%M:%S"))

if __name__ == '__main__':
    print("主线程开始时间：" + str(time.strftime("%Y-%m-%d %H:%M:%S")))
    #初始化实列，传递不同得参数
    t1 = threading.Thread(target=task_thread,args=(3,))
    t2 = threading.Thread(target=task_thread, args=(2,))
    t3 = threading.Thread(target=task_thread, args=(1,))
    #开启三个线程
    t1.start()
    t2.start()
    t3.start()
    #等待运行结束，阻塞主线程
    t1.join()
    t2.join()
    t3.join()
    print("主线程结束时间：" + str(time.strftime("%Y-%m-%d %H:%M:%S")))
