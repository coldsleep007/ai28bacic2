import re

if __name__ == '__main__':
    # .*匹配出除回车换行符的所有字符
    result = re.match(r'.*', 'a\nggt')
    print(result.group())
    result = re.match(r'.*', 'a\nggt', re.S)
    print(result.group())