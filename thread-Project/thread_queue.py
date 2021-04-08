# -*- coding: utf-8 -*-
# @Time    : 2021/2/26 17:50
# @Author  : 海绵宝宝cory！！
# @FileName: thread_queue.py
# @Software: PyCharm
# @Description:线程优先级队列queue,阻塞队列,生产者和消费者彼此之间不直接通信，而是通过阻塞队列来进行通信

import  threading,time
import queue


q = queue.Queue(maxsize=5)

def ProducerA():
    count = 1
    while True:
        q.put(f"冷饮{count}")
        print(f"\n{time.strftime('%H:%M:%S')} A 放入：[冷饮{count}]")
        count += 1
        time.sleep(1)
def  ConsumerB():
    while True:
        print(f"{time.strftime('%H:%M:%S')} B 取出：[冷饮{q.get()}]")
        time.sleep(5)

p = threading.Thread(target=ProducerA)
c = threading.Thread(target=ConsumerB)
c.start()
p.start()
c.join()
p.join()

