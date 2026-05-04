import re

p = r'啊|阿|嘿|呵|哈|啦|嘻|桀'
#定义正则表达式
r = r'啊|嘿|桀'

#分解版
rg_obj = re.compile(r) #传入正则规则,获取正则表达式对象.
result = rg_obj.sub('1',p)  #用来替换  和要被处理的字符串
result = re.compile(r).sub('1',p)

print(result)

s2 = '荷花中华利群黄鹤楼'
result2 = re.sub(r'荷花|黄','*',s2)
print(result2)