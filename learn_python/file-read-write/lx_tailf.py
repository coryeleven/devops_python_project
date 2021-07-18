import time
from bigfiel import file_name
with open(file_name,"rb") as f:
    f.seek(0,2) #将光标移动之文件末尾
    while True:
        line = f.read()
        if line:
            print(line.decode("utf-8"),end="")
        else:
            time.sleep(1)

