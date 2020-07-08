#利用python内部的json解析JSON数据：
import json

json_str = '[{"level":"warn","time":"2020-05-12T00:27:21.646Z","caller":"gw/gw.go:58","msg":"bucket check failed","id":"fdef58610b1559374740","bucket":"xampp","error":"invalid bucket status"}]'
student = json.loads(json_str)
print(type(student))
print(str(student))

# #结果

# 数组转成了列表
#
#
# #结果
# student:[{'name': 'tai', 'age': 23, 'flag': False}, {'name': 'tai', 'age': 23}]