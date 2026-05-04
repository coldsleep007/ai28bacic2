import socket


if __name__ == '__main__':
    str0 = '你好哦,我是小杜😜'
    str1 = str0.encode('utf-8')
    print(str1)
    # 英文字符占1字节，中文占3字节, 其他特殊符号占4字节
    str2 = str1.decode('utf-8')
    print(str2)
    # b'\xe4\xbd\xa0\xe5\xa5\xbd\xe5\x93\xa6,\xe6\x88\x91\xe6\x98\xaf\xe5\xb0\x8f\xe6\x9d\x9c\xf0\x9f\x98\x9c'
    # 你好哦,我是小杜😜



















