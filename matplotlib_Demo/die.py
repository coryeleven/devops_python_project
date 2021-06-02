# -*- coding: utf-8 -*-
# @Time    : 2021/6/2 3:37 下午
# @Author  : Cory-小许同志
# @Email   :  coryeleven@foxmail.com
# @File    : die.py
# @Software : PyCharm
import pygal
from random import randint
class Die():
    """表示一个骰子的类"""
    def __init__(self,num_sides=6):
        self.num_sides = num_sides

    """返回一个位于1和骰子面数之间的数值"""
    def roll(self):
        return  randint(1,self.num_sides)

