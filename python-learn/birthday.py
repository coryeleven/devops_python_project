age = 23;
message = "Happy " + str(age) + "rd Birthday";
print(message);
print(5+3)
print(4 * 2)
print(2 ** 3)
print(8)

print("Cory" + str(age) + "year");

# Cory 2020/4/26
#import  this

bicycles = ['thek','cannondale','redline','specialized']
print(bicycles)
print(bicycles[0]+"\n")
print(bicycles[2])
print(bicycles[1].title())
print(bicycles[-1].title()) # -1 默认返回最后一个列表元素
message = "My first bicycle wos a  " + bicycles[-1].title() + "."
print(message)

motocycle = ['honda','yamaha','suzuki']
print(motocycle)

motocycle[1] = "sansung"
print(motocycle)
motocycle.append('ducati') #append 追加列表元素
print(motocycle)

motocycle.insert(0,"Cory")  #insert 插入列表元素
print(motocycle)

del motocycle[-1] #del 删除列表中的元素
print(motocycle)
print("--------------------")
poped_motocycle = motocycle.pop() #pop 删除列表元素还能继续使用，del直接删除不可以使用
print(motocycle)
print(poped_motocycle)
print("The last motocycle I owned was a " +  poped_motocycle.title() + ".")

print(motocycle)
name = "Cory"
motocycle.remove(name) #remove 删除一个指定的列表元素
print('\n\t\t A ' + name.title() + 'is too expensive for me ')

name_student = ['a','b','c','d']
print(name_student)
print(name_student.remove('d'))
print(name_student)
name_student.append('bc')
print(name_student)
name_student.insert(0,'xiaoxu')
name_student.insert(3,'3A')
name_student.append('Http')
print(name_student)
print(name_student.pop())
print(name_student.pop())
print(name_student.pop())
print(name_student.pop())
print(name_student.pop())
print(name_student)
del name_student[-1]
del name_student[-1]

print(name_student)

cars = ['bmw','audi','toyota','subaru']
print(cars)
# cars.sort() #sort 按照字母顺序排列,修改是永久性的
# print(cars)
# cars.sort(reverse=True)  #reverse 与字母顺序相反，修改是永久性的
# print(cars)
#
print("Here is the original list:")
print(cars)
print("\n Here is the sorted list:")
print(sorted(cars))  #sorted 按照字母排序，只做临时修改
print("\n cars list")
print(cars)
print("按照字母相反的顺序排列")
print("\n Here is original list again:")
print(cars)

print(sorted(cars,reverse=True)) #reverse=True 按照字母反向排列顺序修改，

print(cars)

cars.reverse() #reverse 反转列表排序，永久修改列表
print(cars)
print(len(cars)) #函数len 确定列表的长度

word = ['lundun','henan','beijing','guangzhou']
print(word)
print(sorted(word))
print(sorted(word,reverse=True))
print(word)
word.reverse()
print(word)
word.reverse()
print(word)
word.sort()
print(word)
word.sort(reverse=True)
print(word)
print(word)
print(len(word))
print(word[5])


