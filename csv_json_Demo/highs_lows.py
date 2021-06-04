import csv
import time
from  matplotlib import  pyplot
from _datetime import datetime

filename = 'sitka_weather_07-2014.csv'
# filename = 'sitka_weather_2014.csv'
with open(filename) as f:
    reader = csv.reader(f)   #创建一个阅读器对象
    header_row = next(reader) #返回文件中的下一行
    print(header_row)
    for index,column_header in enumerate(header_row):  #使用enumerate 获取每个元素的索引值
        print(index,column_header)
    dates,highs = [],[]
    for row in reader:
        #日期数据转化为datetime 对象
        current_date = datetime.strptime(row[0],"%Y-%m-%d")
        dates.append(current_date)
        highs.append(int(row[1]))

"""根据数据绘制图形"""
fig = pyplot.figure(dpi=128,figsize=(10,6))
pyplot.plot(dates,highs,c='red')
pyplot.title("July 2014 ",fontsize=20)
pyplot.xlabel('',fontsize=1)

#fig autofmt_xdate 绘制斜的日期标签
fig.autofmt_xdate()
pyplot.ylabel("Temperature(F)",fontsize=10)

#both x,y 轴刻度字号大小都受影响
pyplot.tick_params(axis='both',which='major',labelsize=10)
pyplot.show()


