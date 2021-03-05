# -*- coding: utf-8 -*-
# @Time    : 2021/3/4 10:37
# @Author  : 海绵宝宝cory！！
# @FileName: 04_delete_col.py
# @Software: PyCharm
# @Description: 删除文档
import pymongo
myclient = pymongo.MongoClient("mongodb://cory.net.cn:27017/")
mydb = myclient["mydatabase"]
mycol = mydb["customers"]

#删除一个文档
myquery = {'address': 'Yellow Garden 2'}
mycol.delete_one(myquery)


#删除多个文档
myquery1 = {"address":{"$regex":"^S"}}

x = mycol.delete_many(myquery1)
print(x.deleted_count,"document deleted!")

#删除集合中的所有文档
y = mycol.delete_many({})
print(x.deleted_count,"documents deleted !")