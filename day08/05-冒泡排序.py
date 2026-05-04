def bubble_sort(a):
    i = 0
    j = 0
    for i in range(len(a) - 1):
        flag = True
        for j in range(len(a) - 1 - i):
            if a[j] > a[j + 1]:
                flag = False
                b = a[j + 1]
                a[j + 1] = a[j]
                a[j] = b
        if flag:
            break


if __name__ == '__main__':
    list1 = [3, 5, 7, 1, 9, 6, 2, 8, 4]
    bubble_sort(list1)
    print(list1)
