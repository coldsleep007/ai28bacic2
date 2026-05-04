"""
    你正在开发一个日志分析工具，用于从服务器日志文件server.log中提取用户访问信息。
    每条日志包含时间戳、IP 地址、访问路径和 HTTP 状态码。
    示例日志行如下
    [2025-07-01 10:12:34] IP=192.168.1.1 PATH=/index.html STATUS=200
    [2025-07-01 10:13:45] IP=192.168.1.2 PATH=/login.php STATUS=404

    统计功能：以面向对象的思想实现
        1、统计每个 IP 的访问次数
        2、找出访问次数最多的前 N 个 IP（N 由参数指定）
        3、统计所有请求中状态码的分布（如 200、404、500 等出现次数）
        4、查找最热门的前 N 个访问路径（访问次数最多）
        5、以上统计结果存储到文件中

    分析：
        1- 通过正则表达式一次性将一行内容中的IP、PATH、STATUS全部提取出来
        2- 接着对三部分内容，分别使用split切分函数按照=进行切分，获取对应的值即可
"""
import re


class LogAnalyzer(object):
    # 初始化的时候读取文件内容
    def __init__(self):
        """
            用来存储所有的日志信息，格式如下：
            [
                ["192.168.1.1","/index.html","200"],
                ["192.168.1.2","/login.php","404"]
            ]
        """
        self.log_info_list = []
        with open(file="./data/server.log", mode="r", encoding="UTF-8") as file_obj:
            while True:
                line = file_obj.readline()
                if line == "":
                    print("文件内容读取完成")
                    break
                """
                    为什么不使用try将整个while True包起来？
                        1- 如果整体包起来，那么遇到有问题的数据确实会报错，但是后面正常的数据就不再处理
                        2- 异常处理代码不要把过多不想管的代码包进来，这样会导致性能下降
                """
                try:
                    result = re.match(
                        r"\[(?P<time>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})] (?P<ip>IP=[0-9.]+) (?P<path>PATH=/\S+) (?P<status>STATUS=\d+)",
                        line)
                    ip_info = result.group("ip")
                    path_info = result.group("path")
                    status_info = result.group("status")
                    # print(ip_info,path_info,status_info)
                    # 接着对三部分内容，分别使用split切分函数按照=进行切分，获取对应的值即可
                    ip = ip_info.split("=")[1]
                    path = path_info.split("=")[1]
                    status = status_info.split("=")[1]
                    print(ip, path, status)
                    self.log_info_list.append([ip, path, status])
                except:
                    print("日志数据正则处理异常")
        print(self.log_info_list)

    # 1、统计每个 IP 的访问次数
    def ip_count(self):
        # ip与访问次数的对应关系。key是ip地址，value是访问次数
        self.ip_count_dict = {}
        for i in self.log_info_list:
            ip = i[0]
            count = self.ip_count_dict.get(ip)
            if count == None:
                # 新来的IP，初始化为1
                self.ip_count_dict[ip] = 1
            else:
                # 旧的IP，之前统计过，本次累加1即可
                count += 1
                self.ip_count_dict[ip] = count
        # print("统计每个 IP 的访问次数：", self.ip_count_dict)
        # 以上统计结果存储到文件中
        with open(file="./data/report.txt", mode="w", encoding="UTF-8") as file_obj:
            file_obj.writelines("---每个IP的访问次数---")
            file_obj.writelines("\n")
            for k, v in self.ip_count_dict.items():
                file_obj.writelines(f"IP:{k}\t访问次数:{v}")
                file_obj.writelines("\n")

    # 2、找出访问次数最多的前 N 个 IP（N 由参数指定）
    def topn_ip(self, topn=3):
        # 转成list，方便后续处理
        items = list(self.ip_count_dict.items())
        """
            sort(key=lambda tup:tup[1])代码解释
            sort默认是按第一个值进行排序，本次需求是按照ip排序，不满足需求。我们想通过第二个值，也就是访问次数，降序
            因此可以手动指定key参数，表示自定义排序规则。因为传进去的是元组，访问次数是元组中索引为1的位置
            ✅ key=lambda tup: tup[1] 是什么意思？
            根据元组中的第 2个元素（索引为1） 来排序。
        """
        items.sort(key=lambda tup: tup[1], reverse=True)  # 降序
        print(items)
        # 取前N个，用切片
        result = items[:topn]  #
        print("前N个IP地址", result)
        with open(file="./data/report.txt", mode="a", encoding="UTF-8") as file_obj:
            file_obj.writelines("\n")
            file_obj.writelines("---访问次数最多的前N个IP---")
            file_obj.writelines("\n")
            for ip, count in result:
                file_obj.writelines(f"IP:{ip}\t访问次数:{count}")
                file_obj.writelines("\n")

    # 统计所有请求中状态码的分布（如 200、404、500 等出现次数）
    def status_count(self):
        self.status_count_dict = {}
        for i in self.log_info_list:
            status = i[2]
            count = self.status_count_dict.get(status)
            if count == None:
                # 新来的statue，初始化为1
                self.status_count_dict[status] = 1
            else:
                # 旧的statue，之前统计过，本次累加1即可
                count += 1
                self.status_count_dict[status] = count
        print("统计所有请求中状态码的分布：", self.status_count_dict)
        with open(file="./data/report.txt", mode="a", encoding="UTF-8") as file_obj:
            file_obj.writelines("\n")
            file_obj.writelines("---所有请求中状态码的分布---")
            file_obj.writelines("\n")
            for k, v in self.status_count_dict.items():
                file_obj.writelines(f"状态码:{k}\t访问次数:{v}")
                file_obj.writelines("\n")

    # 查找最热门的前 N 个访问路径（访问次数最多）
    def topn_path(self, topn=3):
        self.path_count_dict = {}
        for i in self.log_info_list:
            path = i[1]
            count = self.path_count_dict.get(path)
            if count == None:
                # 新来的path，初始化为1
                self.path_count_dict[path] = 1
            else:
                # 旧的path，之前统计过，本次累加1即可
                count += 1
                self.path_count_dict[path] = count
        print("查找最热门的前N个访问路径：", self.path_count_dict)
        items = list(self.path_count_dict.items())
        items.sort(key=lambda tup: tup[1], reverse=True)
        result = items[:topn]
        print("最热门的前N个访问路径：", result)
        with open(file="./data/report.txt", mode="a", encoding="UTF-8") as file_obj:
            file_obj.writelines("\n")
            file_obj.writelines("---最热门的前N个访问路径---")
            file_obj.writelines("\n")
            for path, count in result:
                file_obj.writelines(f"访问路径:{path}\t访问次数:{count}")
                file_obj.writelines("\n")


if __name__ == '__main__':
    obj = LogAnalyzer()
    obj.ip_count()
    obj.topn_ip(4)
    obj.status_count()
    obj.topn_path(5)
