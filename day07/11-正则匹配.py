"""
正则表达式介绍:
    概述:
        全称是 Regular Expression, 正则表达式, 即: 正确的, 符合特定规则的式子.
    作用:
        校验, 匹配数据的.
    细节:
        1. 学正则就是学正则表达式的 规则, 不要背, 因为这么多年了, 校验邮箱, 校验手机...等一些列的规则前辈们都写出来, 网上一搜一堆.
        2. 我讲正则的目的: 能用我们学的规则, 看懂别人写的 (正则表达式)式子, 且会根据需求修改即可.
        3. 正则不独属于任意的一门语言, Java, Python...都支持, 且: 正则规则都是一样的, 不同的是 写法不一样.

    Python中 正则的使用步骤:
        1. 导包
            import re
        2. 正则校验.
            re.match(pattern=正则表达式, str, flag)       参1: 正则表达式,  参2: 要校验的字符串, 参3:可选项, 例如: 忽略大小写, 多行模式等.
            re.search(pattern=正则表达式, str, flag)
            re.compile(正则表达式).sub(用来替换的内容, 要被替换的内容)
        3. 获取匹配结果.
            result = re.group()
    上述函数 介绍:
        match:  匹配的意思, 从左往右, 逐个字符进行匹配, 不会跳过任意的1个字符, 要求: 全部匹配才行.
        search: 查找的意思, 从左往右, 从任意的某个字符开始, 只要能匹配上即可.
        compile: 用于替换的.
"""
#     我们要学习的正则规则如下:
#         .           代表: 任意的1个字符
#         \.          取消.的特殊含义, 就是一个普通的. 校验邮箱的时候用, 例如: zhangsan@163.com
#         a           代表: 就是1个普通的字符a
#         [abc]       代表: a,b,c其中的任意1个字符
#         [^abc]      代表: 除了a,b,c外, 任意的1个字符
#         \d          代表: 所有的数字, 等价于 [0-9]
#         \D          代表: 所有的非数字, 等价于 [^0-9]
#         \s          代表: 空白字符, \n, 空格, \t等...
#         \S          代表: 非空白字符, 即: 上述取反.
#         \w          代表: 非特殊字符, 即: 字母, 数字, _ 下划线, 汉字
#         \W          代表: 特殊字符, 即: 上述取反.
#
#         ^           代表: 开头      '^[^abc].*'
#         $           代表: 结尾
#
#         ?           数量词, 至少0次,至多1次
#         +           数量词, 至少1次, 至多n次
#         *           数量词, 代表前边的内容, 至少出现 0次, 至多出现 n次
#         {n}         恰好n次, 多一次少一次都不行.
#         {n,}        至少n次, 至多无所谓
#         {n,m}       至少n次, 至多m次, 包括n和m闭区间
#
#         |           或者的意思.
#         ()
#         \num
#
#         扩展:
#             (?P<分组名>)       给分组起名字
#             (?P=分组名)        使用指定分组的内容
# """
import re
# 需求2: 校验字符串是否包含 it
# match: 从左往右, 逐个字符进行匹配, 不会跳过任意的1个字符, 要求: 全部匹配才行.
result = re.match('.*it.*', 'sdit123sf')
print(result.group())
result = re.match('.*it.*', 'it123sf')
print(result.group())
result = re.match('.*it.*', 'sdit')
print(result.group())
result = re.match('.*it[0-9]{3}', 'sdit999')
print(result.group())

result = re.match('[a-z]*[0-9]*$', 'sdit999')
print(result.group())

# search: 查找的意思, 从左往右, 从任意的某个字符开始, 只要能匹配上即可.
result = re.search('it', 'sdit 123sf')
print(result.group())
result = re.search('it', 'sdit 123sfit')
print(result.group())
result = re.search('it', 'sdit 123sfIt', flags=re.I)
print(result.group())

# 需求1: 把字符串中的"敏感词" 给 替换成 *
old_str = "车主说: 你的刹车片应该换了啊, 嘿嘿"

# 1. 自定义正则规则.
p = r'啊|阿|嘿|呵|哈|啦|嘻|桀'        # pattern: 模板(可以理解为: 正则规则),  字符串前加r表示, 取消转移.

# 2. 基于正则规则, 获取正则对象.
res = re.compile(pattern=p)     # pattern=具体的正则字符串

# 3. 对上述的字符串进行替换.
result = res.sub('A', old_str)  # 返回的是: 字符串.
print(old_str)
print(result)
res = re.compile(p).sub('硒', old_str)
print(res)

# 空字符串和空对象的区别, 空字符串不同于空对象.
print(bool(''))   # False
print(bool(None))   # False




