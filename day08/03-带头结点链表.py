class Node():
    def __init__(self, data):
        self.valu = data
        self.next = None


class llist():
    def __init__(self):
        self.head = Node('🤡')

    def isempty(self):
        return self.head.next == None

    # 头部添加
    def addheadnode(self, data):
        newnode = Node(data)
        newnode.next = self.head.next
        self.head.next = newnode
        print('添加成功')
        self.printlist()

    # 按值查找,返回位置,可能出现多个节点值相同的情况
    def findnode(self, data):
        if self.isempty():
            print('链表为空')
            return
        else:
            count = 1
            flag = False
            cur = self.head.next
            while cur != None:
                if cur.valu == data:
                    print(f'位置为:{count}')
                    flag = True
                count += 1
                cur = cur.next
            if flag == False:
                print(f'没有此节点')

    # def findnode(self, data):
    #     if self.isempty():
    #         print('链表为空')
    #         return
    #
    #     count = 1
    #     cur = self.head.next
    #
    #     try:
    #         while cur.valu != data:
    #             count += 1
    #             cur = cur.next
    #         print(f'数据 {data} 的位置为: {count}')
    #     except AttributeError:
    #         print(f'没有找到值为 {data} 的节点')

    # 链表长度
    def length(self):
        count = 0
        cur = self.head
        while cur.next:
            count += 1
            cur = cur.next
        print(f'链表长度为: {count}')
        return count

    # 末尾添加
    def addtailnode(self, data):
        newnode = Node(data)
        if self.isempty():
            self.head.next = newnode
        else:
            current = self.head
            while current.next != None:
                current = current.next
            current.next = newnode
        self.printlist()

    def printlist(self):
        current = self.head
        while current != None and current.next != None:
            print(f'{current.valu}->', end='')
            current = current.next
        print(f'{current.valu}', end='\n')

    def insertnode(self, pos, data):
        newnode = Node(data)
        if self.isempty():
            self.head.next = newnode
            print(f'插入成功，当前链表为：', end='')
            self.printlist()
        elif pos < 0:
            print(f'小于0,插入头部')
            self.addheadnode(data)
        elif pos > self.length():
            print(f'超出链表长度,插入尾部')
            self.addtailnode(data)
        else:
            current = self.head
            for i in range(pos - 1):
                current = current.next
            newnode.next = current.next
            current.next = newnode
        self.printlist()

    # 安值删除
    def removenode(self, data):
        if self.isempty():
            print('列表为空,删除失败!')
        else:
            current = self.head
            while current.next != None:
                if current.next.valu == data:
                    current.next = current.next.next
                    print('删除成功!')
                current = current.next
        self.printlist()

    # 按位置删除
    def removepos(self, pos):
        if self.isempty():
            print('列表为空,删除失败!')
        else:
            current = self.head
            for i in range(pos - 1):
                current = current.next
                if current.next == None:
                    print('位置不存在!')
                    return
            current.next = current.next.next
            print('删除成功!')
        self.printlist()

    # 链表逆至
    def reverse(self):
        if self.isempty():
            print('链表为空')
        else:
            # 头插法
            current = self.head.next
            p = current.next
            self.head.next = None
            while current != None and p != None:
                current.next = self.head.next
                self.head.next = current
                current = p
                p = current.next
            current.next = self.head.next
            self.head.next = current
        self.printlist()

    # 菜单,通过用户的输入选择功能
    def menu(self):
        while True:
            # print('🍔🍟🌭🍿🍕🍗🍖🍙🍥🍧🍰🎂🍪🍩🧁🍯🍭🍬🍷🍸🍹🍼')
            print('👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑')
            print("------------------ 链表操作菜单 --------------------")
            print("1. 在头部添加节点  2. 在尾部添加节点  3. 在指定位置插入节点")
            print("4. 按值删除节点    5. 按位置删除节点  6. 打印当前链表")
            print("7. 逆置链表       8. 按值查找节点    9. 链表长度   ")
            print("10. 退出程序       ")
            print("👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑👑")
            # print("🧋🥝🍇🍉🍋‍🟩🍋🍌🍓🍒🌽🫐🍆🥑🌸🍋‍🟩🥭🍺🍨🍝🍢🍪")
            choice = input("请输入你的选择 (1-8): ")
            if choice == '1':
                data = input("请输入要添加的数据: ")
                self.addheadnode(data)
            elif choice == '2':
                data = input("请输入要添加的数据: ")
                self.addtailnode(data)
            elif choice == '3':
                try:
                    pos = int(input("请输入要插入的位置: "))
                    data = input("请输入要插入的数据: ")
                    self.insertnode(pos, data)
                except ValueError:
                    print("请输入正确的数字!")
            elif choice == '4':
                data = input("请输入要删除的值: ")
                self.removenode(data)
            elif choice == '5':
                try:
                    pos = int(input("请输入要删除的位置: "))
                    self.removepos(pos)
                except ValueError:
                    print("请输入正确的数字!")
            elif choice == '6':
                print("当前链表为：")
                self.printlist()
            elif choice == '7':
                print("正在逆置链表...")
                self.reverse()
            elif choice == '10':
                print("感谢使用，程序已退出。")
                break
            elif choice == '8':
                data = input('亲输入要查找的结点:')
                print(f'正在查找!')
                self.findnode(data)
            elif choice == '9':
                self.length()
            else:
                print("无效的选项，请重新输入 (1-8)!")


if __name__ == '__main__':
    llist1 = llist()
    llist1.menu()
