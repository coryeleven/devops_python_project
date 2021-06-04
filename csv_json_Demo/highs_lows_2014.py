import csv
from datetime import  datetime
from matplotlib import  pyplot as plt

# filename = 'sitka_weather_2014.csv'
filename = 'death_valley_2014.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    print(header_row)
    dates,highs,lows = [],[],[]
    for row in reader:
        try:
            current_date = datetime.strptime(row[0],"%Y-%m-%d")
            high = int(row[1])
            low = int(row[3])
        except ValueError:
            print(current_date,'missing data')
        else:
            dates.append(current_date)
            highs.append(high)
            lows.append(low)


#根据数据绘制图型
fig = plt.figure(dpi=128,figsize=(10,6))
#alpha 指定颜色的透明度，0 完全透明，1 不透明
plt.plot(dates,highs,c='red',alpha=0.5)
plt.plot(dates,lows,c='green',alpha=0.5)

# 使用facecolor 来填充颜色
plt.fill_between(dates,highs,lows,facecolor='blue',alpha=0.3)  # 使用facecolor 来填充颜色
#设置图形的格式
plt.title("Deaily high and low temperatures - 2014",fontsize=24)
plt.xlabel('Time',fontsize=1)
fig.autofmt_xdate()
plt.ylabel("Temperature(F)",fontsize=10)
plt.tick_params(axis='both',which='major',labelsize=10)
plt.show()
