class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


# 1. 创建二叉树类
class BinaryTree:
    def __init__(self):
        self.root = None

    # 2. 判断是否为空
    def is_empty(self):
        return self.root is None

    # 3. 添加节点（按层次顺序添加）
    def add(self, val):
        node = TreeNode(val)
        if self.is_empty():
            self.root = node
            return

        queue = [self.root]
        while queue:
            cur = queue.pop(0)
            if not cur.left:
                cur.left = node
                return
            else:
                queue.append(cur.left)
            if not cur.right:
                cur.right = node
                return
            else:
                queue.append(cur.right)

    # 4. 先序遍历（递归）
    def preorder(self, node):
        if node:
            print(node.val, end=' ')
            self.preorder(node.left)
            self.preorder(node.right)

    # 5. 中序遍历（递归）
    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.val, end=' ')
            self.inorder(node.right)

    # 6. 后序遍历（递归）
    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.val, end=' ')

    # 7. 层序遍历（广度优先）
    def level_order(self):
        if self.is_empty():
            print("Tree is empty.")
            return
        queue = [self.root]
        while queue:
            node = queue.pop(0)
            print(node.val, end=' ')
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

    # 8. 获取树的高度（深度）
    def height(self, node):
        if not node:
            return 0
        left_height = self.height(node.left)
        right_height = self.height(node.right)
        return max(left_height, right_height) + 1

    # 9. 获取树的宽度（使用层序遍历统计每层节点数）
    def width(self):
        if self.is_empty():
            return 0
        max_width = 0
        queue = [self.root]
        while queue:
            level_size = len(queue)
            max_width = max(max_width, level_size)
            for _ in range(level_size):
                node = queue.pop(0)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return max_width

    # 10. 查找父节点和当前节点
    def find_node_and_parent(self, target_val):
        if self.is_empty():
            return None, None

        if self.root.val == target_val:
            return self.root, None

        queue = [(self.root, None)]
        while queue:
            node, parent = queue.pop(0)
            if node.val == target_val:
                return node, parent
            if node.left:
                queue.append((node.left, node))
            if node.right:
                queue.append((node.right, node))
        return None, None

    # 11. 删除节点（只支持删除叶子节点）
    def delete(self, val):
        node_to_delete, parent = self.find_node_and_parent(val)
        if not node_to_delete:
            print(f"Node {val} not found.")
            return

        if node_to_delete.left or node_to_delete.right:
            print(f"Cannot delete node {val}: it is not a leaf node.")
            return

        if parent:
            if parent.left and parent.left.val == val:
                parent.left = None
            elif parent.right and parent.right.val == val:
                parent.right = None
        else:
            # 删除根节点
            self.root = None
        print(f"Node {val} deleted.")

    # 12. 修改节点值
    def update(self, old_val, new_val):
        node, _ = self.find_node_and_parent(old_val)
        if node:
            node.val = new_val
            print(f"Node value updated from {old_val} to {new_val}.")
        else:
            print(f"Node {old_val} not found.")

    # 13. 查找节点是否存在
    def contains(self, val):
        node, _ = self.find_node_and_parent(val)
        return node is not None

    # 14. 打印树的结构（图形化输出）
    def print_tree(self):
        def get_tree_depth(node):
            if not node:
                return 0
            return 1 + max(get_tree_depth(node.left), get_tree_depth(node.right))

        def print_levels(node, level, space):
            if not node:
                return
            if level == 1:
                print(space, end='')
                print(str(node.val).center(total_space * 2 - 1), end='')
            elif level > 1:
                print_levels(node.left, level - 1, space)
                print_levels(node.right, level - 1, space)

        depth = get_tree_depth(self.root)
        total_space = 2 ** (depth - 1)
        for i in range(1, depth + 1):
            print_levels(self.root, i, ' ' * total_space)
            print()


if __name__ == '__main__':
    tree = BinaryTree()
    tree.add('1')
    tree.add('6')
    tree.add('7')
    tree.add('9')
    tree.add('4')
    tree.add('2')
    tree.print_tree()
    tree.preorder(tree.root)

