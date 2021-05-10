# -*- coding: utf-8 -*-
# @Time    : 2021/4/21 17:44
# @Author  : 海绵宝宝cory！！
# @FileName: redis_connection.py
# @Software: PyCharm
# @Description:

import  redis
#初始化redis实列 （decode_response=True redis取出字节修改字符串）
r = redis.StrictRedis(host='cory.net.cn',port=6379,password='Cory#123',db=0,decode_responses=True)
pool = redis.ConnectionPool(host='cory.net.cn',port=6379,password='Cory#123',db=0,decode_responses=True)
#Redis 和 StrictRedis, StrictRedis 用于实现大部分官方的命令，Redis 是 StrictRedis 的子类，用于向后兼用旧版本。redis 取出的结果默认是字节，我们可以设定 decode_responses=True 改成字符串。

r.set('foo','bar1')

print(r['foo'])
print(r.get('foo'))
print(type(r.get('foo')))


print(r.set('name','runoob'))
print(r.get('name'))