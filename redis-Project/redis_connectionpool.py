import  redis,time
pool = redis.ConnectionPool(host="cory.net.cn",port=6379,password='Cory#123',decode_responses=True)
r = redis.Redis(connection_pool=pool)

r.set("name","cory")
print(r.get("name"))


# ex - 过期时间（秒） 这里过期时间是3秒，3秒后p，键food的值就变成None
# r.set("food","mutton",ex=3)
# print(r.get("food"))
# time.sleep(3)
# print(r.get("food"))


# px - 过期时间（豪秒） 这里过期时间是3豪秒，3毫秒后，键foo的值就变成None
# r.set("food","beef",px=1000)
# print(r.get("food"))
# time.sleep(1)
# print(r.get("food"))

# nx - 如果设置为True，则只有name不存在时，当前set操作才执行 （新建
# True--不存在  如果键food不存在，那么输出是True；如果键food已经存在，输出是None
print(r.set("food","water",nx=True))


#.xx - 如果设置为True，则只有name存在时，当前set操作才执行 （修改）
print(r.set('food','water',xx=True))

# 设置值，只有name不存在时，执行设置操作（添加）,fruit1 不存在，输出则为True
print(r.setnx("fruit1",'water'))

# setex(name, time, value),time - 过期时间（数字秒 或 timedelta对象）
# r.setex("fruit2",5,'origin')
# time.sleep(5)
# print(r.get('fruit2'))

# time_ms - 过期时间（数字毫秒 或 timedelta对象）
# r.psetex('frulit3',5000,'apple')
# time.sleep(5)
# print(r.get('frulit3'))

#批量设置多个值
# r.mset(name1="v1", name2="v2") # 这里k1 和k2 不能带引号 一次设置对个键值对
# print(r.mget("name1", "name2"))   # 一次取出多个键对应的值
# print(r.mget("k1"))

#批量获取多个值
print(r.mget("food","name","admin"))

#getset (name,values) 设置新值并获取原来的值
print(r.getset("food","1123123"))
print(r.get("food"))

# getrange (key,start,end)  一个汉字三个字节
r.set("cn_name","小许同志")
r.set("cn_name1","cory")
print(r.get('cn_name'))
print(r.getrange('cn_name',0,2))
print(r.getrange('cn_name',0,-1))
print(r.getrange('cn_name1',0,2))

# setrange (name,offect,value) 修改字符串的内容，从指定的字符串索引开始向后替换
r.setrange('cn_name1',1,'c')
print(r.get('cn_name1'))

#strlen (name),返回name 的长度
print(r.get('food'))
print(r.strlen('food'))

#incr(self,name,amount=1),自增 name 对应的值，当 name 不存在时，则创建 name＝amount，否则，则自增。点击数的增加使用redis的INCR命令

print(r.set('visit:food:totals',10086))
print(r.get('visit:food:totals'))
r.incr('visit:food:totals')
r.incr('visit:food:totals')
r.incr('visit:food:totals')
print(r.get('visit:food:totals'))

#incrbyfloat(self,name,amount=1.0)自增 name对应的值，当name不存在时，则创建name＝amount，否则，则自增。
r.set('foo1','123.0')
r.set('foo2','234.0')
print(r.mget('foo1','foo2'))
r.incrbyfloat('foo1',amount=10.0)
print(r.mget('foo1','foo2'))

# decr(self, name, amount=1),自减 name 对应的值，当 name 不存在时，则创建 name＝amount，否则，则自减。
r.decr('foo1',3)
print(r.mget('foo1','foo2'))

#append(key,value) 在redis name 对应的值后面追加字符串
r.append('foo1','jaha')
print(r.mget('foo1','foo2'))