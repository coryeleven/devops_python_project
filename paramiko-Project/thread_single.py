# -*- coding: utf-8 -*-
# @Time    : 2021/2/5 18:18
# @Author  : 海绵宝宝cory！！
# @FileName: threadPython.py
# @Software: PyCharm
# @Description: 多线程 调用 paramiko,单线程Demo

from time import  sleep
import  threading
def loop0():
    print("loop 0 is start")
    sleep(3)
    print("loop 0 is down")

def loop1():
    print("loop 1 is start")
    sleep(3)
    print("loop 1 is down")

def main():
    print("all is start")
    loop0()
    loop1()
    print("all is down")

if __name__ == '__main__':
    main()

