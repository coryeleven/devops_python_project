# -*- coding: utf-8 -*-
# @Time    : 2021/4/8 17:06
# @Author  : 海绵宝宝cory！！
# @FileName: input_argv.py
# @Software: PyCharm
# @Description:

import  sys,os

data = input("please enter your data:")
print(type(data))
print(data)


#python input_argv.py  1 2 3
#sys.argv[0] 表示当前python脚本的名称
print(sys.argv)
# 绝对路径
print(os.path.abspath(sys.argv[0]))


