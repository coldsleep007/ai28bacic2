# 不带头结点的链表
class Node:
    """链表节点"""
    def __init__(self, data):
        self.data = data  # 节点存储的数据
        self.next = None  # 指向下一个节点的引用


class LinkedList:
    """单向链表"""
    def __init__(self):
        self.head = None  # 链表的头节点

    def is_empty(self):
        """判断链表是否为空"""
        return self.head is None

    def append(self, item):
        """在链表末尾添加一个节点"""
        node = Node(item)
        if self.is_empty():
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node

    def insert(self, pos, item):
        """在指定位置插入元素"""
        if pos <= 0:
            print("插到最前面")
            node = Node(item)
            node.next = self.head
            self.head = node
        else:
            cur = self.head
            count = 0
            # 找到插入位置的前一个节点
            while cur and count < pos - 1:
                cur = cur.next
                count += 1
            if cur is None:
                print("位置超出范围")
                return
            # 插入节点
            node = Node(item)
            node.next = cur.next
            cur.next = node

    def remove(self, item):
        """删除值为 item 的节点"""
        cur = self.head
        pre = None
        while cur:
            if cur.data == item:
                # 判断是否是头节点
                if pre is None:
                    self.head = cur.next
                else:
                    pre.next = cur.next
                print(f"已删除 {item}")
                return
            else:
                pre = cur
                cur = cur.next
        print(f"{item} 不在链表中")

    def travel(self):
        """遍历链表并打印所有元素"""
        cur = self.head
        items = []
        while cur:
            items.append(str(cur.data))
            cur = cur.next
        print(" -> ".join(items))


if __name__ == '__main__':
    llist = LinkedList()
    llist.append(1)
    llist.append(2)
    llist.travel()
    llist.insert(-1, 9)
    llist.travel()
    llist.append(6)
    llist.append(10)
    llist.travel()