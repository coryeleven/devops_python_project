# -*- coding: utf-8 -*-
# @Time    : 2021/2/22 11:31
# @Author  : 海绵宝宝cory！！
# @FileName: thread_sync_condition.py
# @Software: PyCharm
# @Description: 多线程同步之Condition
import threading
class Boy(threading.Thread):
    def __init__(self,cond,name):
        super(Boy,self).__init__()
        self.cond = cond
        self.name = name

    def run(self):
        self.cond.acquire()
        print(self.name + ":嫁给我吧！")
        self.cond.notify() #挂起线程
        self.cond.wait() #释放内部所占用的锁，同时线程被挂起，直到接受通知被唤醒或超时，
        print(self.name + ":我单膝下跪，送上戒指")
        self.cond.notify()
        self.cond.wait()
        print(self.name + ": Li 太太，你的选择太明智了")
        self.cond.release()
class Girl(threading.Thread):
    def __init__(self,cond,name):
        super(Girl,self).__init__()
        self.cond = cond
        self.name = name
    def run(self):
        self.cond.acquire()
        self.cond.wait()
        print(self.name + ":没有情调，不够浪漫，不答应")
        self.cond.notify()
        self.cond.wait()
        print(self.name + ":好吧，答应你了")
        self.cond.notify()
        self.cond.release()
cond = threading.Condition()
boy = Boy(cond,"LiLei")
girl = Girl(cond,"HanMeiMei")
girl.start()
boy.start()