import re

print(re.match('.it', 'ait'))  # .代表任意一个字符
print(re.match('.it', 'aait'))  # 报错
print(re.match('.it', 'aitb'))  # <re.Match object; span=(0, 3), match='ait'>

result = re.match('.it', 'ait')
if result != None:
    print(f'佩佩到:{result.group()}')
