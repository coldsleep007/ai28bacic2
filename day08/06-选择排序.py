# 选择排序
def select_sort(a):
    i = 0
    for i in range(len(a)-1):   # 也可以不-1
        min = i
        for j in range(i + 1, len(a)):
            if a[j] < a[min]:
                min = j
        a[i], a[min] = a[min], a[i]
        print(a)


if __name__ == '__main__':
    list1 = [8, 1, 6, 3, 7, 4, 5, 9]
    select_sort(list1)
