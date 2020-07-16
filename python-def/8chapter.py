#实参和形参
def greet_user(username):   #形参
    # 函数体
    print("Hello " + username.title() + ".")
greet_user("Cory") #实参调用函数传给函数的信息

#8-1
def display_message():
    msg = "I'm learning to store code in functions."
    print(msg)
display_message()

#8-2
def favorite_book(book):
    print("\n")
    print(book.title() + "is one of my favorite books")
favorite_book("The Abstract Wild")

#位置参数
def decribe_pet(animal_type, pet_name):
    print("\nI have a " + animal_type + ".")
    print("My " + animal_type.title() + "'s name is " + pet_name.title() + ".")
decribe_pet("hamster","harry")
#调用多次函数
decribe_pet("Cory","cat")
#关键字实参
decribe_pet(animal_type="Cory",pet_name="dog")

#形参默认值
def decribe_pet(pet_name,animal_type="Duck"):
    print("\nI have a " + animal_type.title() + ".")
    print("My " + animal_type.title() + "'s name is " + pet_name.title() + ".")
decribe_pet(pet_name="whille")
decribe_pet("jack")
#传递实参，忽略默认值
decribe_pet(pet_name="Sira",animal_type="hamster")

#位置参数，关键字参数(形参=实参)
decribe_pet("whille")
decribe_pet(pet_name="whille1")
decribe_pet("harry","hamster")
decribe_pet(pet_name="harry",animal_type="hamster")
decribe_pet(animal_type="hamster1",pet_name="harry1")

#8-3
def make_shirt(size, message):
    """指出要制作的T恤什么样。"""
    print("\nI'm going to make a " + size + " t-shirt.")
    print('It will say, "' + message + '"')

make_shirt('large', 'I love Python!')
make_shirt(message="Readability counts.", size='medium')

#8-4
def make_shirt(size='large', message='I love Python!'):
    """指出要制作的T恤什么样。"""
    print("\nI'm going to make a " + size + " t-shirt.")
    print('It will say, "' + message + '"')

make_shirt()
make_shirt(size='medium')
make_shirt('small', 'Programmers are loopy.')

#8-5
def describe_city(city, country='chile'):
    """描绘城市。"""
    msg = city.title() + " is in " + country.title() + "."
    print(msg)

describe_city('santiago')
describe_city('reykjavik', 'iceland')
describe_city('punta arenas')

#返回值
def get_formatted_name(first_name,last_name):
    '''返回整洁的名字'''
    msg = first_name + " " + last_name
    return msg.title
get_formatted_name("jimi","hendix")

#实参可选
def get_formatted_name(first_name,last_name,middle_name = ' ',):
    print("\n返回整洁的名字")
    if middle_name:
        full_name = first_name + " " + middle_name + " " + last_name
    else:
        full_name = first_name  + " " + last_name
    return  full_name.title()
musician = get_formatted_name("jhon","hooker")
print(musician)

#返回字典
def build_person(first_name,last_name,age=""):
    print("返回一个字典，其中包含一个人的信息")
    perspons = {'first':first_name,"last":last_name}
    if age:
        perspons['age'] = age
    return  perspons
musician = build_person("j","k",12)
print(musician)

#函数结合wihle循环
# def get_formatted_name(first_name,last_name):
#     print("Return Name")
#     full_name = first_name + " " + last_name
#     return  full_name
# while True:
#     print("\nPleast tell your name ?")
#     print("(enter 'q' at any time quit)")
#     f_name = input("First name :")
#     if f_name == "q":
#         break
#     l_name = input("Last name :")
#     if l_name == "q":
#         break
#     reques = get_formatted_name(f_name,l_name)
#     print(reques)

#8-6城市名
def city_country(city_name,country):
    print("返回一个类似于'Santiago, Chile'的字符串。")
    print (city_name.title() + " , " + country.title())

city_country('santiago','chile')

def city_country(city_name,country):
    print("返回一个类似于'Santiago, Chile'的字符串。")
    return city_name.title() + " , " + country.title()

city = city_country('ushuaia','argentina')
print(city)

#8-7 专辑
def make_album(artist, title, tracks=0):
    """创建一个包含专辑信息的字典。"""
    album_dict = {
        'artist': artist.title(),
        'title': title.title(),
        }
    if tracks:
        album_dict['tracks'] = tracks #添加键值对
    return album_dict
album = make_album('metallica', 'ride the lightning')
print(album)

album = make_album('beethoven', 'ninth symphony')
print(album)


#8-8用户的编辑
# def make_album(artist, title, tracks=0):
#     """创建一个包含专辑信息的字典。"""
#     album_dict = {
#         'artist': artist.title(),
#         'title': title.title(),
#         }
#     if tracks:
#         album_dict['tracks'] = tracks #添加键值对
#     return album_dict
# # 生成提示语。
# title_prompt = "\nWhat album are you thinking of? "
# artist_prompt = "Who's the artist? "
#
# # 让用户知道如何退出。
# print("Enter 'quit' at any time to stop.")
# while True:
#     artists = input(title_prompt)
#     if artists == "quit":
#         break
#     titles = input(artist_prompt)
#     if titles == "quit":
#         break
# album = make_album(artists,titles)
# print(album)
# print("\nThanks for respomding!")

#传递列表
def greet_users(names):
    for name in names:
        msg =  "\nHello " + name.title() + "!"
        print(msg)

usernames = ["Ty","boy","girl"]
greet_users(usernames)

#在函数中修改列表
print("模拟打印每个设计，知道没有未打印的设计为止")
def print_models(unprinted_models,complete_models):
    """
    模拟打印每个设计，知道没有未打印的设计为止
    打印每个设计后,都将其移动至列表complete_models中
    """
    while unprinted_models:
        current_models = unprinted_models.pop()
        #模拟打印过程
        print("Printing model :" + current_models.title())
        complete_models.append(current_models)
unprinted_models = ['iphone','huawei','xiaomi']
complete_models = []
print_models(unprinted_models,complete_models)
print(unprinted_models[:],complete_models)
print(complete_models)
def show_complete(complete_models):
    #显示打印好的所有模型
    print("\nThe following models have been printed!")
    for complete_model in complete_models:
        print(complete_model)
show_complete(complete_models)


#禁止函数修改列表
#8-9
print("\n.....")
# def show_magiccians(magaicians):
#     for name in magaicians:
#         print( name.title())
# magaicians = ["harry houdini","david blaine","teller"]
# show_magiccians(magaicians)

#8-10
'''
def show_magicians(magicians):
    """打印列表中每个魔术师的名字。"""
    for magician in magicians:
        print(magician)

def make_great(magicians):
    """在每个魔术师的名字中都加入字样the Great。"""
    # 新建一个列表，用于存储修改后的魔术师名字。
    great_magicians = []

    # 在每个魔术师的名字中都加入字样the Great，并将其添加到great_magicians中。
    while magicians:
        magician = magicians.pop()
        great_magician = magician + ' the Great'
        great_magicians.append(great_magician)

    # 将修改后的名字放回到列表magicians中。
    for great_magician in great_magicians:
        magicians.append(great_magician)

magicians = ['Harry Houdini', 'David Blaine', 'Teller']
show_magicians(magicians)
print("\n")
make_great(magicians)
show_magicians(magicians)
'''


#8-11

def show_magicians(magicians):
    """打印列表中每个魔术师的名字。"""
    for magician in magicians:
        print(magician)

def make_great(magicians):
    """在每个魔术师的名字中都加入字样the Great。"""
    # 新建一个列表，用于存储修改后的魔术师名字。
    great_magicians = []

    # 在每个魔术师的名字中都加入字样the Great，并将其添加到great_magicians中。
    while magicians:
        magician = magicians.pop()
        great_magician = magician + ' the Great'
        great_magicians.append(great_magician)

    # 将修改后的名字放回到列表magicians中。
    for great_magician in great_magicians:
        magicians.append(great_magician)
    return magicians

magicians = ['Harry Houdini', 'David Blaine', 'Teller']
show_magicians(magicians)

#副本，切片表示法[:],创建副本，函数传递的副本可保留原始列表的内容,副本可用于哥哥该
print("\nGreat magicians:")
great_magicians = make_great(magicians[:])
show_magicians(great_magicians)

#任意传递参数的实参 *toppings
print("\n元组 ")
def make_pizza(*toppings):
    for pizza in toppings:
        print("-" + pizza)

make_pizza("pepperoni")
make_pizza("mushrooms","green peppers","extra cheese")

#综合使用位置实参和任意数量参数
def make_pizza(size,*toppings):
    '''概述要制作的披萨'''
    print("\nMaking a " + str(size))
    for pizza in toppings:
        print("-" + pizza)
make_pizza(23,"perp")
make_pizza(35,"green peppers","extra cheese")

#使用任意数量的关键字实参
def build_profile(first,last,**user_info):
    profile = {}
    profile["first_name"] = first
    profile["last_name"] = last
    for key,value in user_info.items():
        profile[key] = value
    return profile
user_profile = build_profile("xy","haiche",
                             a="princes")
print(user_profile)


#8-12
def make_sandwich(*items):
    """使用指定的食材制作三明治"""
    print("\nI'll make you a great sandwich:")
    for a in items:
        print(" ...adding " + a.title() + " to your sandwich:")
    print("Your sandwich is ready!")

make_sandwich('roast beef','chedder cheese','letture','honey djjion')
make_sandwich('turkey', 'apple slices', 'honey mustard')
make_sandwich('peanut butter', 'strawberry jam')

#8-13

print("Test")


#8-14
def make_car(manufacturer, model, **options):
    """创建一个表示汽车的字典。"""
    car_dict = {
        'manufacturer': manufacturer.title(),
        'model': model.title(),
        }
    for option, value in options.items():
        car_dict[option] = value

    return car_dict
my_outback = make_car('subaru', 'outback', color='blue', tow_package=True)
print(my_outback)

my_accord = make_car('honda', 'accord', year=1991, color='white',
        headlights='popup')
print(my_accord)

