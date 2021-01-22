# -*- coding: utf-8 -*-
# @Time    : 2021/1/22 17:24
# @Author  : 海绵宝宝cory！！
# @FileName: demo9.py
# @Software: PyCharm
import sys
from sys  import  path


print(sys.path)
print(dir())
print(__name__)

#脚本自己执行，不是被被人调用
if __name__ == "__main__":
    print('Hello')