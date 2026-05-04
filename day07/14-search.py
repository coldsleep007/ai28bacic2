import re

if __name__ == '__main__':
    result = re.search(r'[a]', 'abcdaafg')
    if result:
        print(result.groups())
    else:
        print('没有匹配到')
    # 匹配所有, 返回一个列表
    result = re.findall(r'[a]', 'abcdaafg')
    if result:
        print(result, type(result))
    else:
        print('没有匹配到')
