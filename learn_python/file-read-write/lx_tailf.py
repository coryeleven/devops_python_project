# encoding = 'utf-8'
import time

with open('log.txt','rb') as f:
    f.seek(0,2)
    while True:
        line = f.read()
        if line:
            print(line.decode('utf-8'),end= '')
        else:
            time.sleep(2)