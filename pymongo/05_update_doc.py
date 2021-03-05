# -*- coding: utf-8 -*-
# @Time    : 2021/3/4 16:16
# @Author  : 海绵宝宝cory！！
# @FileName: 05_update_doc.py
# @Software: PyCharm
# @Description: update_one() 方法来更新 MongoDB 中调用的记录或文档。
import pymongo
myclient = pymongo.MongoClient("mongodb://cory.net.cn:27017/")
mydb = myclient["mydatabase"]
mycol = mydb["customers"]

#修改单个文档
myquery = {"address":"Valley 345"}
newmyquery = {"$set":{"address":"Shenzhen"}}
mycol.update_one(myquery,newmyquery)
for x in mycol.find():
    print(x)


#更改多个以S 开头的文档
# myquery = { "address": { "$regex": "^S" } }
# newvalues = { "$set": { "name": "Minnie" } }
# x = mycol.update_many(myquery, newvalues)
# print(x.modified_count, "documents updated.")