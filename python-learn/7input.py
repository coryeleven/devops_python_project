# message = input("Tell me something , and I will repeat it back to you !\n")
# print(message)

# name = input("Please enter your name:\t")
# print("Hello," + name + "!")


#存储成一个变量提示信息
'''
prompt = "If you tell us who are you , we can personalize the message you see."
prompt += "\nWhat is your first name?\n"
name = input(prompt)
print(name)



height = input("How tall are you, in inches? ")
height = int(height)   #int函数
print(height)
if height >= 36:
    print("\nYou're tall enough to ride!")
else:
    print("\nYou'll be able to ride when you're a little older!")
'''


#求模运算符
# height = input("How tall are you, in inches? ")
# height = int(height)   #int函数
# if height % 2 == 0:
#     print("\nThe number " + str(height) + " is even.")
# else:
#     print("\nThe number " + str(height) + " is add.")


#7-1
# car = input("What kind of car would you like? ")
# print("Let me see if I can find you a " + car.title() + ".")

7-2
party_size = input("How many people are in your dinner party tonight? ")
party_size = int(party_size)
if party_size > 8:
    print("I'm sorry, you'll have to wait for a table.")
else:
    print("Your table is ready.")