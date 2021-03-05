# -*- coding: utf-8 -*-
# @Time    : 2021/3/4 9:28
# @Author  : 海绵宝宝cory！！
# @FileName: 4_find_sort.py
# @Software: PyCharm
# @Description:  sort() 方法按升序或降序对结果进行排序


import pymongo
myclient = pymongo.MongoClient("mongodb://cory.net.cn:27017/")
mydb = myclient["mydatabase"]
mycol = mydb["customers"]

#sort("name", 1) # 升序 sort("name", -1) # 降序
mydoc = mycol.find().sort("name",1)
for i in mydoc:
    print(i)
