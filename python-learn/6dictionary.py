#声明一个键值对
alient = {'color':'green','point':5 }
print(alient['color'])
print(alient['point'])
aline_0 = {'color':'red','points':'5'}
newpoint = aline_0['points']
print("You just earend " + str(newpoint) + "points!")

#添加键值对
aline_0['x_position']=0
aline_0['y_position']=100
print(aline_0)


#修改键值对
aline_1={}
aline_1['color']='red'
aline_1['point']='0'
print(aline_1)
aline_1['color']='yellow'
print(aline_1)

alient_2 = {'x_position':'0','y_position':'25','speed':'medium'}
print(alient_2)
if alient_2['speed'] == 'slow':
    x_increment=1
elif alient_2['speed'] == 'medium':
    x_increment = 2
else:
    x_increment = 3

#删除键值对
print(alient)
print(alient['color'])
del alient['color']
print(alient)

#类似与对象组成的字典
favorite_languages = {
    'jen':'python',
    'sarah':'c',
    'edward':'ruby',
    'phil':'python'
}

print("\nserah's favorite language is " +
      favorite_languages['sarah'].title())

for name,language in favorite_languages.items():
    print('\n'+name.title() + "'s" + "favorite language is " + language.title())

#动手试一试
#6-1
dictory_name = {
    'first_name':'Jeany',
    'last_name':'hanhna',
    'age':'24',
    'city':'shenzhen'
}
print(dictory_name)

#6-2
print("6-2")
aliens = []
for aliens_number in range(0,20):
    print(aliens_number)
    new_aliens = {'color':'green','point':5,'speed':'slow'}
    aliens.append(new_aliens)

for alien in aliens[0:3]:
    if alien['color'] == 'green':
        alien['color'] = 'yellow'
        alien['speed'] = 'medium'
        alien['points'] = 10
    elif alien['color'] == 'yellow':
        alien['color'] = 'red'
        alien['speed'] = 'fast'
        alien['points'] = 15

# Show the first 5 aliens:
for alien in aliens[0:5]:
    print(alien)
print("...")




#遍历键值对
user_0 = {
    'username':'efermi',
    'first':'enrico',
    'last':'fermi'
}

#遍历字典for 循环
for key,value in user_0.items():
    print("\nKey" + key)
    print("Value" + value)

#遍历字典中的所有键
favorite_languages = {
    'jen':'python',
    'sarah':'c',
    'edward':'ruby',
    'phil':'python'
}



for name in favorite_languages.keys():
    print(name.title())

#遍历字典中的所有值
for name in set(favorite_languages.values()):
    print(name.upper())

#6-4
glossary = {
    'string': 'A series of characters.',
    'comment': 'A note in a program that the Python interpreter ignores.',
    'list': 'A collection of items in a particular order.',
    'loop': 'Work through a collection of items, one at a time.',
    'dictionary': "A collection of key-value pairs.",
    'key': 'The first item in a key-value pair in a dictionary.',
    'value': 'An item associated with a key in a dictionary.',
    'conditional test': 'A comparison between two values.',
    'float': 'A numerical value with a decimal component.',
    'boolean expression': 'An expression that evaluates to True or False.',
    }
for word,definition in glossary.items():
    print("\n" + word.title() + ":" + definition.title())


#6-5
rivers = {
    'nile': 'egypt',
    'mississippi': 'united states',
    'fraser': 'canada',
    'kuskokwim': 'alaska',
    'yangtze': 'china',
    }

for river,country in rivers.items():
    print("\nThe " + river.title() + "flows through " + country.title())

print("\nThe following rivers are included in this data set:")
for name in rivers.keys():
    print("- " + name.title())

print("\nThe following countries are included in this data set:")
for country in rivers.values():
    print("- " + country.title())

#6-5
favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'ruby',
    'phil': 'python',
    }

for name, language in favorite_languages.items():
    print(name.title() + "'s favorite language is " +
        language.title() + ".")
print('\n')
coders = ['phil', 'josh', 'david', 'becca', 'sarah', 'matt', 'danielle']
for coder in coders:
    if coder in favorite_languages.keys():
        print("Thank you for taking the poll, " + coder.title() + "!")
    else:
        print(coder.title() + ", what's your favorite programming language?")


#字典列表 嵌套
print("\n")
aline_0 = {'color':'green','points':5}
aline_1 = {'color':'yellow','points':10}
aline_2 = {'color':'red','points':15}
aliens = [aline_0,aline_1,aline_2]
for a in aliens:
    print(a)

print('\n')
aliens = []
for aliens_number in range(0,30):
    new_aliens = {'color':'green','points':aliens_number,'speed':'slow'}
    aliens.append(new_aliens)

for alien in aliens[:5]:
    print(alien)
print('....')

print('Total number of aliens :' + str(len(aliens)))

#创建一个用户存储外星人的列表
print('\n')
aliens = []
for alien_name in range(0,20):
    new_alien = {'color':'red','points':5,'speed':'slow'}
    aliens.append(new_alien)
print(aliens)
for alien in aliens[0:3]:
    if alien['color'] == 'red':
        alien['color'] = 'yellow'
        alien['points'] = 10
        alien['spedd'] = 'medium'
    elif alien['color'] == 'red':
          alien['color'] = 'green'
          alien['points'] = 15
          alien['spedd'] = 'fast'
for alien in aliens[0:5]:
    print(alien)
print('....')

#字典中嵌套一个列表
#列1
pizza = {
    'crust': 'thick',
    'topping': ['mushrooms','extra cheese']
}
print("You ordered a " + pizza['crust'] + '- crust pizza' +
      'with the folling toppings:')
for topping in pizza['topping']:
    print('\t'+ topping)
#列2
favorite_languages = {
    'jen':['python','ruby'],
    'sarch':['c'],
    'edward':['ruby','go'],
    'phil':['python','haskell']
}
for name,languages in favorite_languages.items():
    print("\n" + name.title() + "'s favorite languages are:")
    for language in languages:
        print('\t' + language)

#在字典中存储字典
users = {
    'aeinstein':{
        'first':'albert',
        'last':'einstein',
        'location':'princeton',
    },
    'mcurie':{
        'first':'marie',
        'last':'curie',
        'location':'paris',
    },
}
for username,user_info in users.items():
    print("\n Username: " + username)
    full_name = user_info['first'] + " " + user_info['last']
    location = user_info['location']
    print("\tFull name: " + full_name)
    print("\tLocation: " + location.title())

#6-7
print('\n')
people = []
person = {
    'first_name':'eric',
    'last_name':'matthes',
    'age':43,
    'city':'sitka',
}
people.append(person)

person = {
    'first_name':'ever',
    'last_name':'matthes',
    'age':5,
    'city':'sitka',
}
people.append(person)
print(people)
for person in people:
    name = person['first_name'].title() + " " + person['last_name'].title()
    age = str(person['age'])
    city = person['city'].title()
    print(name + ", of " + city + ", is " + age + " years old.")
print('....')

#6-8
# 创建一个用于存储宠物的空列表。
pets = []

# 定义各个宠物并将其存储到列表中。
pet = {
    'animal type': 'python',
    'name': 'john',
    'owner': 'guido',
    'weight': 43,
    'eats': 'bugs',
}
pets.append(pet)

pet = {
    'animal type': 'chicken',
    'name': 'clarence',
    'owner': 'tiffany',
    'weight': 2,
    'eats': 'seeds',
}
pets.append(pet)
pet = {
    'animal type': 'dog',
    'name': 'peso',
    'owner': 'eric',
    'weight': 37,
    'eats': 'shoes',
}
pets.append(pet)

# 显示每个宠物的信息。
for pet in pets:
    print("\nHere's what I know about " + pet['name'].title() + ":")
    for key, value in pet.items():
        print("\t" + key + ": " + str(value))

#6-9
favorite_places = {
    'eric': ['bear mountain', 'death valley', 'tierra del fuego'],
    'erin': ['hawaii', 'iceland'],
    'ever': ['mt. verstovia', 'the playground', 'south carolina']
    }
for name,city in favorite_places.items():
    print("\n " + name.title() + "likes the following places:")
    for place in city:
        print("\t " + place.title() )

#6-10
print('\n')
favorite_numbers = {
    'mandy': [42, 17],
    'micah': [42, 39, 56],
    'gus': [7, 12],
    }
for name,number in favorite_numbers.items():
    print("\n" +  name.title() + "likes the folling numbers:")
    for number in number:
        print("\t" + str(number))

#6-11
cities = {
    'santiago': {
        'country': 'chile',
        'population': 6158080,
        'nearby mountains': 'andes',
        },
    'talkeetna': {
        'country': 'alaska',
        'population': 876,
        'nearby mountains': 'alaska range',
        },
    'kathmandu': {
        'country': 'nepal',
        'population': 1003285,
        'nearby mountains': 'himilaya',
        }
    }
for city,cityinfo in cities.items():
    country = cityinfo['country'].title()
    population = cityinfo['population']
    mountains = cityinfo['nearby mountains'].title()

    print("\n" + city.title() + 'is in' + country + '.')
    print("  It has a population of about " + str(population) + ".")
    print("  The " + mountains + " mountains are nearby.")



#set 去除重复的列表
favorite_languages = {
    'jen':'python',
    'sarah':'c',
    'edward':'ruby',
    'phil':'python'
}
for lang in set(favorite_languages.values()):
    print(lang)
