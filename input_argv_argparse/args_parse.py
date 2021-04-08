# -*- coding: utf-8 -*-
# @Time    : 2021/4/8 17:12
# @Author  : 海绵宝宝cory！！
# @FileName: args_parse.py
# @Software: PyCharm
# @Description:
import  argparse

parser = argparse.ArgumentParser()
parser.description = "please enter your data"
parser.add_argument("-a","--inputA",help="this is a parameter a",dest="argA",default="0")
parser.add_argument("-b","--inputB",help="this is a parameter b",type=int,default="1")
args = parser.parse_args()
print("parameter a is :", args.argA)
print("parameter b is :",args.inputB)