"""
def outer():
    x = 10
    def inner():
        print(x)
    return inner
f = outer()
f()
"""


# 设计一个装饰器，限制函数调用次数（最多3次），超出后提示“已达上限”。


def call_limit(max_calls):
    def outer(func):
        call_count = 0

        def inner():
            nonlocal call_count
            if call_count >= max_calls:
                print("已达上限")
            else:
                call_count += 1

        return inner

    return outer


@call_limit(3)
def sample_function():
    print("函数执行")


if __name__ == '__main__':
    sample_function()
    sample_function()
    sample_function()
    sample_function()
# 测试调用
