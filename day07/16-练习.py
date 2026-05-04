# 请编写程序,匹配出1开头的所有11位手机号码, 举例: 18866668888
import re

# result = re.findall(r'1\d{10}', '18866668888')
# if result:
#     print(result)
# else:
#     print('没有匹配到')

# 匹配出163的邮箱地址，且@符号之前有4到10位字母数字下划线，举例: binzi@163.com
# result = re.findall(r'[a-zA-Z0-9_]{4,10}@163.com', 'binzi@163.com')
# if result:
#     print(result)
# else:
#     print('没有匹配到')

# result = re.match(r'(?P<name>[a-zA-Z]+)@(?P<company>[a-zA-Z]+)\.com', 'username@companyname.com ')
# result = re.match(r'(?P<name>[a-zA-Z]+)@(?P<company>[a-zA-Z]+)\.com', 'binzi@google.com')
# if result:
#     name = result.group('name')
#     print(name)
# else:
#     print('没有匹配到')

#
# 网站要求用户输入用户名和密码进行注册。编写程序以检查用户输入的密码是否有效。
# 以下是检查密码的标准：
# [az]之间至少1个字母
# [0-9]之间至少1个数字
# [AZ]之间至少1个字母
# [$＃@]中的至少1个字符
# 交易密码的最小长度：6
# 交易密码的最大长度：12
# 您的程序应接受逗号分隔的密码序列，并将根据上述条件进行检查。符合条件的密码将被打印，每个密码之间用逗号分隔。
# 例子 如果输入以下密码作为程序输入：ABd1234@1,a F1#,2w3E*,2We3345
# 程序输出结果为: ABd1234@1






