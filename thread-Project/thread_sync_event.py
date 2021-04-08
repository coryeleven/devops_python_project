# -*- coding: utf-8 -*-
# @Time    : 2021/2/26 17:28
# @Author  : 海绵宝宝cory！！
# @FileName: thread_sync_event.py
# @Software: PyCharm
# @Description: event 用于线程之间的通信

import threading,time

class Boy(threading.Thread):
    def __init__(self,cond,name):
        super(Boy,self).__init__()
        self.cond = cond
        self.name = name

    def run(self):
        print(self.name + ":嫁给我吧！")
        self.cond.set() #挂起线程
        time.sleep(1)
        self.cond.wait()
        print(self.name + ":我单膝下跪，送上戒指")
        self.cond.set()
        time.sleep(1)
        self.cond.wait()
        self.cond.clear()
        print(self.name + ": Li 太太，你的选择太明智了")

class Girl(threading.Thread):
    def __init__(self,cond,name):
        super(Girl,self).__init__()
        self.cond = cond
        self.name = name

    def run(self):
        self.cond.wait()
        self.cond.clear()
        print(self.name + ":没有情调，不够浪漫，不答应")
        self.cond.set()
        time.sleep(1)
        self.cond.wait()
        print(self.name + ":好吧，答应你了")
        self.cond.set()

cond = threading.Event()
boy = Boy(cond,"LiLei")
girl = Girl(cond,"HanMeiMei")
girl.start()
boy.start()