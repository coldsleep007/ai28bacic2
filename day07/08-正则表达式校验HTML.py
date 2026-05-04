import re

html = '<td><a href="/hangye/qiche/pinpai/36.html" title="大众" target="_blank" class="cty"></td>'
pattern = re.compile(r'title="(.*)" t')
match = pattern.search(html)

result = re.search(r'title="(.*)" t',html)
if result:
    print(result.group(1))

import re
'''
string = "联系我手机号码是 123-4567-8901，还有一个备用号码是 987-6543-2109。"
result = re.findall(r'\d{3}-\d{4}-\d{4}',string)
for i in result:
    print(i)'''

text = "我的邮箱是abc123@gmail.com，请发送邮件至该地址。其他邮箱地址为hello@outlook.com和test@test.org。"
result = re.finditer(r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',text)
for i in result:
    print(i)