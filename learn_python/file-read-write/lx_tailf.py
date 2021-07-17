import time
import os 
print(os.getcwd())
with open("./ad.txt","rb") as f:
    f.seek(0,2)
    while True:
        line = f.read()
        if line:
            print(line.decode("utf-8"),end="")
        else:
            time.sleep(1)

