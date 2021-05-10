import os

with open("ad.txt",encoding='utf-8') as read_f,open(".ad.txt.swap","w") as write_f:
    # data = read_f.read()
    # print(data)
    # data = data.replace('is','xuhaicheng')

    for line in read_f:
        line = line.replace("is","11")
        write_f.write(line)
        print(line.rstrip())
os.remove("ad.txt")
os.rename(".ad.txt.swap","ad.txt")


