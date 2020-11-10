name = "cory xu"
last_name = "ada"
print(name.title())  #title 是以首写字母大写的方式显示每个单词
print(name.upper())  #upper 是将字符传以大写的方式显示
print(name.lower())  #lower 是将字符传以小写的方式显示
print("Hello,\n"+ name.title() + "  "+last_name.title())  #python 使用+号来合并字符传

favorite_language='  Python   '
print(favorite_language.rstrip()) #rstrip 去除字符传末尾的空白

favorite_language1=favorite_language.rstrip()
print(favorite_language1.lstrip()) #lstrip 去除字符传开头的空白

