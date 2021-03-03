# -*- coding: utf-8 -*-
# @Time    : 2021/3/2 16:11
# @Author  : 海绵宝宝cory！！
# @FileName: thread_pool.py
# @Software: PyCharm
# @Description:线程池 pool
# 计算密集型任务使用多线程

from multiprocessing.dummy import Pool as ThreadPool
import time
def run(n):
    time.sleep(2)
start = time.time()
for i in range(5):
    run(1)
print("单线程顺序执行时间," + str(time.time() - start))
print(time.time())
start2 = time.time()
pool = ThreadPool(processes=5)
result = pool.map(run,range(5))
pool.close()
pool.join()
print("线程池（5）并发执行时间," + str(time.time() - start2))


