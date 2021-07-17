# -*- coding: utf-8 -*-
# @Time    : 2021/1/27 14:44
# @Author  : 海绵宝宝cory！！
# @FileName: 01_class_test.py
# @Software: PyCharm


#面向过程
school = {
    'linux':[],
    'python':[]
}
def regiset(major,stdent):
    #pass
    if major in school:
        school[major].append(stdent)
        print("报名成功")
    else:
        print("Sorry,报名失败！")

if __name__ == '__main__':
    stdent = {
        "name":"cory",
        "age":"24",
        "gender":"男",
        "major":"python"
    }
regiset(stdent.get('major'),stdent)
print(school)

