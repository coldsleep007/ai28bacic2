import re


if __name__ == '__main__':
    result = re.match(r'[a]', 'abcdefg')
    if result:
        print(result)
    result = re.match(r'[a]', 'abcdeAfg',re.IGNORECASE)
    if result:
        print(result)