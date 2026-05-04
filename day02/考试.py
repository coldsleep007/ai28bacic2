"""
2）定义一个singer类(歌手类)，包含初始化init方法：
成员属性: 歌曲名 歌手名字
成员方法：fans()：打印“XXX歌手的YYY歌曲持续打榜，粉丝为喜欢的歌手打call”
XXX为对象的歌手名字，YYY为对象的歌曲名；

（3）在歌手类外面完成以下功能：
 1）通过程序逐行读取singer.txt文件内容，
 根据每行数据创建对应歌手对象并赋值，依次将歌手对象存入列表。
 \2）遍历列表，获取元素并调用对象的fans方法
"""

class singer(object):

    def __init__(self,music,name):
        self.music = music
        self.name = name

    def fans(self):
        print(f'{self.name}歌手的{self.music}歌曲持续打榜，粉丝为喜欢的歌手打call')

if __name__ =='__main__':
    singer_list = []
    with open('./singer.txt', 'r', encoding='utf-8') as file:
        for line in file:
            data = line.strip().split(',')
            if len(data) == 2:
                song_name, singer_name = data
                sing = singer(song_name, singer_name)
                singer_list.append(sing)

    for singer in singer_list:
        singer.fans()


"""
data = line.strip().split(',')  
这行代码主要用于对从文件中读取的一行文本进行处理，其具体含义如下：
 
1.  line ：这是从文件中读取的一行文本内容。
例如，假设从文件中读取到的一行为  "青花瓷,周杰伦\n" ，
这里的  line  就代表这个字符串。
​
2.  strip() ：这是字符串的一个方法。
 strip()  方法会去除字符串两端的空白字符
（包括空格、制表符  \t 、换行符  \n  等）。
例如，对于字符串  "  hello \n" ， "  hello \n".strip()  会返回  "hello" 。在上述代码中， line.strip()  就是对从文件中读取的一行文本去除两端的空白字符，所以如果  line  为  "青花瓷,周杰伦\n" ， line.strip()  会返回  "青花瓷,周杰伦" 。
​
3.  split(',') ：这也是字符串的一个方法，
它会根据指定的分隔符将字符串分割成一个列表。 split(',')  
表示以逗号  ,  作为分隔符进行分割。
例如，对于字符串  "apple,banana,cherry" ， "apple,banana,cherry".split(',')  会返回  ['apple', 'banana', 'cherry'] 。在上述代码中， line.strip().split(',')  会将去除两端空白字符后的字符串按逗号进行分割，所以如果  line.strip()  返回  "青花瓷,周杰伦" ，那么  line.strip().split(',')  会返回  ['青花瓷', '周杰伦'] ，并将这个列表赋值给变量  data 。
"""
