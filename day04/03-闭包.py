# def out_er():
#     a = 100
#
#     def inner():
#         nonlocal a
#         a = a + 1
#         print(a)
#
#     return inner


def a(num1):
    def b(num2):
        print(num1 + num2)
        print('b')
    return b


if __name__ == '__main__':
    # f = out_er()
    # f()
    a(10)(20)
    c = a(10)
    print(c)  # <function a.<locals>.b at 0x000001A26E47CAE0>
