"""
字符串和二进制的相互转换
例如，把字符串`黑马程序员`转换为二进制数据（此过程：编码）
把b`itheima`（b打头表示二进制数据）转换为字符串（此过程：解码）。
格式:
   字符串.encode(encoding = '码表名')  编码:字符串=>二进制形式, UTF-8
   二进制字符串.decode(encodeing = '码表名') 解码:二进制字符串 -> 字符串形式  UTF-8
细节:
1.编解码时，码表要一致，否则可能出现: 乱码的情况.
2、数字，英文字母，特殊符号，无论在什么码表中，都只占 1个字节.
中文在 GBK码表(国内常用)中 占 2个字节，
在utf-8(万国码，统一码)码表中 占了3个字节.
3.b'内容’这种写法 是 二进制形式的字符串，只针对于:字母，数字，特殊符号有效，针对于中文无效
即:b'abc123!@#'可以，b'你好’不行
"""

#中文编码
s1 = '黑马'
#不写码表 默认UTF-8
bs1= s1.encode()                   #b'\xe9\xbb\x91\xe9\xa9\xac'
bs2= s1.encode(encoding='UTF-8')   #b'\xe9\xbb\x91\xe9\xa9\xac'
bs3= s1.encode(encoding='gbk')     #b'\xba\xda\xc2\xed'
print(bs1)
print(bs2)
print(bs3)
print(type(bs1))
print(type(bs2))
print(type(bs3))

#数字 字母 特殊符号编码
s2 = '1336#%jkdfn'
bs4= s2.encode(encoding='UTF-8')   #b'1336#%jkdfn'
bs5= s2.encode(encoding='gbk')     #b'1336#%jkdfn'
print(bs4)
print(bs5)
print(type(bs4))
print(type(bs5))

#演示解码
bs1 = b'\xe9\xbb\x91\xe9\xa9\xac'
bs3 = b'\xba\xda\xc2\xed'
bs2 = b'1336#%jkdfn'
s1 = bs1.decode(encoding='UTF-8')
print(s1)
print(type(s1))

s2 = bs2.decode(encoding='UTF-8')
s3 = bs3.decode(encoding='gbk')
print(s2)
print(type(s2))
print(s3)
print(type(s3))