# -*- coding: utf-8 -*-
# @Time    : 2021/3/2 10:08
# @Author  : 海绵宝宝cory！！
# @FileName: 1_mongo.py
# @Software: PyCharm
# @Description:
#导入模块
from pymongo import MongoClient
#建立连接
client=MongoClient("cory.net.cn",27017)

#数据库名admin
db=client.admin
#认证用户密码
db.authenticate('admin','123456')
#创建集合和数据
db.test.insert({"name":"this is test4"})
col=db.test
#打印数据输出
for item in col.find():
    print(item)
#关闭连接
client.close()