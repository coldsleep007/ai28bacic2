import time

# start = time.time()
# for i in range(0, 1001):
#     for j in range(0, 1001):
#         for k in range(0, 1001):
#             if i + j + k == 1000 and i ** 2 + j ** 2 == k ** 2:
#                 print(i, j, k)
# end = time.time()
# print(end - start)

# 运行效率变化
start = time.time()
for i in range(0, 1001):
    for j in range(0, 1001):
        k = 1000 - i - j
        if i ** 2 + j ** 2 == k ** 2:
            print(i, j, k)
end = time.time()
print(end - start)





