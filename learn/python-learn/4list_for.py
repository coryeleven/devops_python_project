#声明一个列表
magicans = ['alice','david','carolina']

# for 循环
for i in magicans:
    print(i.title() + ",that was a great trick")
    print("I can't wait to see your nexr trick," + i.title() + "\n")

print("Thank you , everyone. That was a great magic show !")

#range函数生成一系列数字
for value in range(1,10): #
    print(value)

#list() 输出一个列表
numbers = list(range(1,5))
print(numbers)

# range() 指定步长，函数从2开始，每次加3，直至达到或不超过终值
even_numbers = list(range(2,20,3))
print(even_numbers)

# ** 乘方运算
squares = []
for values in range(1,11):
    square = values**2
    squares.append(square) #append 追加之列表元素的末尾

print(squares)

#统计计算
print(max(squares))
print(min(squares))
print(sum(squares))

#列表解析
square1 = [i**2 for i in range(1,5)]
print(square1)

for i in range(1,21):
    print(i)


print(list(range(1,100001)))


numbers = []
for i in range(1,100001):
    number = numbers.append(i)
print(sum(numbers))
print(max(numbers))
print(min(numbers))

for i in range(1,20,2):
    print(i)
print(list(range(1,20,2)))
print(list(range(3,30,3)))

numbers = [i**3 for i in range(1,11)]
print(numbers)



#切片

players = ['charles','martina','michael','florence','eli']
print(players[0:3])
print(players[1:4])
#切片终止于末尾
print(players[3:])

#-3 代表输出列表中最后三名队员

print(players[-3:])

#遍历切片

print(players)
print("Here are the first three players on my team:")
for player in players[1:]:
    print(player.title())


#复制列表

my_foods = ['pizza','falafel','carrot cake']
friend_foods = my_foods[:]

print("\nMy favrorite foods are:")
print(my_foods)
for i in my_foods[:]:
    print(i)
print("\nMy friend's favorite foods are:")
for i in friend_foods[:]:
    print(i)

my_foods.append('cannoli') #追加一个新的列表元素
friend_foods.append('ice cream')
print("\nMy favrorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods)

city = ['zhengzhou','guangzhou','shanghai','beijing','shenzhen']
print(city)
print(city[:3])
print(len(city))
print(city[3:4])
print(city[-3:])

#元组 python 将不可能修改的列表称为元组,使用（）定义
deimension = (100,20)
print(deimension[0])
# deimension[0]=200
print(deimension)
#遍历元组中所有的值
for i in deimension:
    print(i)
deimension = (123,456)
for i in deimension:
    print(i)


restaurant = ('米饭','面食','粥','黄焖鸡','煲仔饭')
print(restaurant)
for i in restaurant:
    print(i)
#restaurant[0] = '盖浇饭'
restaurant = ('米饭','面食','粥','酸菜鱼','烤肉拌饭')
print(restaurant)
for i in restaurant:
    print(i)