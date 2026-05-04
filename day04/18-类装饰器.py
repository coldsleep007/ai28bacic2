import time


class MyObj:
    @staticmethod
    def outer_fn(old_fn):
        def inner_fn(*args,**kwargs):
            # time.time()获取当前时间戳（从1970-01-01 00：00：00到目前过去的（毫）秒数）
            start = time.time()
            old_fn(*args,**kwargs)
            end = time.time()
            print(f"函数运行耗时：{end - start}")
        return inner_fn

    @outer_fn
    def my_sum(self):
        total_result = 0
        for i in range(1000000):
            total_result += i
        print(f"求和的结果：{total_result}")

    @outer_fn
    def my_sum1(self, start, end, step):
        total_result = 0
        for i in range(start, end, step):
            total_result += i
        print(f"求和的结果：{total_result}")


if __name__ == '__main__':
    my_obj = MyObj()
    my_obj.my_sum()
    my_obj.my_sum1(0, 10, 2)