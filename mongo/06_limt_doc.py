# -*- coding: utf-8 -*-
# @Time    : 2021/3/4 16:54
# @Author  : 海绵宝宝cory！！
# @FileName: 06_limt_doc.py
# @Software: PyCharm
# @Description: limit() 方法接受一个参数，定义的数字表示返回的文档数。
import pymongo
myclient = pymongo.MongoClient("mongodb://cory.net.cn:27017/")
mydb = myclient["mydatabase"]
mycol = mydb["customers"]

for  i  in mycol.find().limit(5):
    print(i)