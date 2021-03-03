# -*- coding: utf-8 -*-
# @Time    : 2021/3/3 17:40
# @Author  : 海绵宝宝cory！！
# @FileName: 3_find_collection.py
# @Software: PyCharm
# @Description: 查询集合中的数据
import  pymongo
myclient = pymongo.MongoClient("mongodb://cory.net.cn:27017/")
mydb = myclient["mydatabase"]
mycol =mydb["customers"]

#查询集合中的数据
# x = mycol.find_one()
# for y in mycol.find():
#     print(y)

#find() 方法的第二个参数是描述包含在结果中字段的对象。不允许在同一对象中同时指定 0 和 1 值（除非其中一个字段是 _id 字段）。
# 如果指定值为 0 的字段，则所有其他字段的值为 1，反之亦然
for x in mycol.find({},{"_id":0,"name":1,"age":1}):
    print(x)

print(mycol.find_one())

#不打印name,这一列
print(mycol.find_one({},{"name":0}))



print("------高级查询------\n")

#查询 address Park Lane 38
myquery = { "address": "Park Lane 38" }
mydoc = mycol.find(myquery)
for i in mydoc:
  print(i)

#查找地址以字母 "S" 或更高开头的文档：
print("\n#查找地址以字母S或更高开头的文档")
myquery = {"address":{"$gt":"S"}}
mydoc = mycol.find(myquery)
for x in mydoc:
    print(x)

#使用正则表达式来筛选
print("\n使用正则表达式来筛选")
myquery = {"address":{"$regex":"^L"}}
mydoc = mycol.find(myquery)
for y  in mydoc:
    print(y)