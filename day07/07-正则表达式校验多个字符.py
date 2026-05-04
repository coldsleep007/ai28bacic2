import re

result = re.search('^\dit','a1it')

result1 = re.search('it[xyz0-9]','itxjsv') #佩佩到itx
#校验手机号

result2 = re.search('^1[3-9]\d{9}','13179462266')

result3 = re.match(r'^([A-Z])([A-Z])\2\1$','ABBA')
if result3:
    print(f'匹配到:{result3.group()}')

else:
    print('未匹配成功!')