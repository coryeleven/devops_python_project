import os

with open("ad.txt") as read_f,open(".ad.txt.swap","w") as write_f:
    # data = read_f.read()
    # print(data)
    # data = data.replace('is','xuhaicheng')
    # write_f.write(data)
    for line in read_f:
        line = line.replace("was","is")
        write_f.write(line)
os.remove("ad.txt")
os.rename(".ad.txt.swap","ad.txt")


