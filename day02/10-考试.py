"""
题目：实现一个“银行账户”类，要求：

属性：账户名（name）、余额（balance）。
方法：
deposit(amount)：存款。
withdraw(amount)：取款（余额不足时提示）。
__str__：返回账户信息。
您的答案
"""
class Account():
    name = '账户'
    __account = 100
    def deposit(self,a):
        self.__account +=a

    def withdraw(self,b):
        if self.__account <b:
            print('余额不足')
        self.__account -=b

    def __str__(self):
        return '账户名:%s  余额:%d' %(self.name,self.__account)
