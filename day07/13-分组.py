import re


def or_fn():
    fruits = ['apple', 'orange', 'banana']
    for fruit in fruits:
        result = re.match('apple|orange', fruit)
        if result:
            print(result.group())
        else:
            print('no match')


# 匹配邮箱函数
def email_fn(emal):
    result = re.match(r'^[\w]+@(126|163|qq).(com)$', emal)
    if result:
        print(result.group())
    else:
        print('no match')


# 分组序号从1开始 后面相同时使用斜杠加数字形式引用
def group_fn():
    result = re.match(r"([a-z])\1([0-9])\2\1\1", 'aa11aa')
    if result:
        print(result.group())
    else:
        print('no match')


def group_fn1(http):
    result = re.match(r"(<[a-zA-Z]+>)([a-zA-Z]+)(</[a-zA-Z]+>)", http)
    if result:
        print(result.group())
    else:
        print('no match')


def group_fn2():
    result = re.match(r"([a-z]+)([0-9]+)([A-Z]+)", 'ab123XYZ')
    print(result.group())   # 匹配全员
    print(result.group(0))  # 匹配全员
    print(result.group(1))  # 匹配第一个分组
    print(result.group(2))
    print(result.group(3))


if __name__ == '__main__':
    or_fn()
    email_fn('zhangsan@163.com')
    email_fn('zhangsan@126.com')
    email_fn('zhangsan@qq.com')
    group_fn()
    group_fn2()
    group_fn1('<html>asgeerg</html>')
