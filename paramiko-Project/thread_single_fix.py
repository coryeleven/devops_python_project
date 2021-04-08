# -*- coding: utf-8 -*-
# @Time    : 2021/2/5 19:01
# @Author  : 海绵宝宝cory！！
# @FileName: thread_single_fix.py
# @Software: PyCharm
# @Description: 多线程运行
from time import  sleep
import  threading
def loop(num,sleeptime):
    print("loop %s is start" %num)
    sleep(sleeptime)
    print("loop %s is down" %num)

def main():
    sleep_list = [2,3]  #睡眠时间
    lenth = len(sleep_list) #获取列表长度
    thread_list = []
    print("all is start")
    # for i in range(lenth):
    #     loop(i,sleep_list[i])
    # print("all is down")
    for i in range(lenth):
        #threading.Thread 就是多线程来执行我们的功能
        t = threading.Thread(target=loop,args=(i,sleep_list[i])) #按照列表的长度和列表内容调用函数
        thread_list.append(t) #将生成的线程追加到列表

    for t in thread_list:
        t.start() #开始遍历列表，执行线程
    for i in thread_list:
        t.join() #挂起线程，到所有线程结束
    print("all is down")

if __name__ == '__main__':
    main()