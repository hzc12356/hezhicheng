import re
from collections import Counter

def task4():
    # 正则：整行日志，命名分组
    log_pattern = re.compile(
        r'(?P<date>\d{4}-\d{2}-\d{2})\s+'          # 日期 例如2024-03-05
        r'(?P<time>\d{2}:\d{2}:\d{2})\s+'          # 时间 08:12:33
        r'(?P<ip>\d{1,3}(?:\.\d{1,3}){3})\s+'      # IP地址，非捕获分组(?:...)
        r'(?P<method>GET|POST|DELETE)\s+'          # 请求方法
        r'(?P<url>\S+)\s+'                         # 完整URL
        r'(?P<status>\d{3})\s+'                     # 状态码
        r'(?P<cost>\d+(?:\.\d+)?)'                 # 响应耗时
    )

    # URL二次正则分组：提取协议、主机、端口、路径、查询串
    url_pattern = re.compile(
        r'(?P<protocol>https?)://'
        r'(?P<host>[\w\-.]+)'
        r'(?::(?P<port>\d+))?'    # 端口可选
        r'(?P<path>/[^?]*)?'      # 访问路径
        r'(?:\?(?P<query>.+))?'   # 查询参数，?后面内容
    )

    parse_result = []
    ip_count = Counter()
    status_count = Counter()

    # 读取日志文本
    content = """2024-03-05 08:12:33 192.168.1.24 GET https://campus.edu.cn/course/detail?id=1024&tab=comment 200 0.031
2024-03-05 08:12:35 192.168.1.24 GET https://campus.edu.cn/static/app.js 200 0.004
2024-03-05 08:13:02 10.12.7.88 POST https://campus.edu.cn/api/login 200 0.152
2024-03-05 08:13:40 10.12.7.88 GET http://mirror.campus.edu.cn/python/re.html 200 0.008
2024-03-05 08:14:11 172.16.32.5 GET https://campus.edu.cn/course/list?page=2&size=20 200 0.047
2024-03-05 08:15:00 172.16.32.5 GET https://campus.edu.cn/course/detail?id=2051 404 0.002
2024-03-05 08:16:27 192.168.1.90 GET https://campus.edu.cn/user/profile?id=7 302 0.005
2024-03-05 08:17:45 10.12.7.88 GET https://campus.edu.cn/api/score?term=2024-2025-1 500 0.233
2024-03-05 08:18:09 192.168.1.24 GET https://campus.edu.cn/static/logo.png 200 0.003
2024-03-05 08:19:52 10.12.7.88 POST https://campus.edu.cn/api/upload 413 1.204
2024-03-05 08:21:16 172.16.32.5 GET https://docs.python.org/zh-cn/3/library/re.html 200 0.318
2024-03-05 08:22:38 192.168.1.90 GET https://github.com/psf/requests/issues/6234 200 0.477
2024-03-05 08:23:01 192.168.1.24 GET https://campus.edu.cn/course/detail?id=1024&tab=homework 200 0.029
2024-03-05 08:24:44 10.12.7.88 GET http://10.0.0.8:8080/health 200 0.001
2024-03-05 08:25:19 172.16.32.5 POST https://campus.edu.cn/api/submit?course=8&round=2 201 0.086
2024-03-05 08:26:57 192.168.1.90 GET https://campus.edu.cn/notice?keyword=regex&page=1 200 0.041
2024-03-05 08:28:03 192.168.1.24 GET https://campus.edu.cn/notice?keyword=正则&page=1 200 0.039
2024-03-05 08:29:30 10.12.7.88 GET https://campus.edu.cn/api/user/avatar?id=88 304 0.006
2024-03-05 08:31:12 172.16.32.5 GET https://cdn.static.edu.cn/lib/jquery.min.js 200 0.011
2024-03-05 08:32:48 192.168.1.24 GET https://campus.edu.cn/course/list?page=3&size=50&sort=new 200 0.055
2024-03-05 08:34:20 10.12.7.88 GET https://campus.edu.cn/api/score?term=2024-2025-1 200 0.198
2024-03-05 08:35:51 192.168.1.90 DELETE https://campus.edu.cn/api/comment?id=331 403 0.004
2024-03-05 08:37:06 172.16.32.5 GET https://campus.edu.cn/ 200 0.012
2024-03-05 08:38:39 192.168.1.24 GET https://campus.edu.cn/course/detail?id=9999 404 0.002
2024-03-05 08:40:15 10.12.7.88 GET http://mirror.campus.edu.cn/python/re.html 200 0.007"""

    lines = content.splitlines()

    for line in lines:
        line = line.strip()
        if not line:
            continue
        m_log = log_pattern.match(line)
        if not m_log:
            print(f"解析失败行：{line}")
            continue
        log_info = m_log.groupdict()   # 命名分组转为字典
        ip_count[log_info["ip"]] += 1
        status_count[log_info["status"]] += 1

        url_str = log_info["url"]
        m_url = url_pattern.match(url_str)
        if m_url:
            url_info = m_url.groupdict()
            url_info["port"] = url_info["port"] if url_info["port"] else "无"
            url_info["path"] = url_info["path"] if url_info["path"] else "/"
            url_info["query"] = url_info["query"] if url_info["query"] else "无"
        else:
            url_info = {"protocol":"","host":"","port":"无","path":"","query":"无"}

        item = {**log_info,**url_info}
        parse_result.append(item)

    # 打印表头
    print("="*130)
    print(f"{'日期':<12}{'时间':<10}{'IP':<15}{'方法':<6}{'状态码':<6}{'耗时':<8}{'协议':<7}{'主机':<28}{'端口':<5}{'路径':<35}{'查询参数'}")
    print("="*130)
    for row in parse_result:
        print(f"{row['date']:<12}{row['time']:<10}{row['ip']:<15}{row['method']:<6}{row['status']:<6}{row['cost']:<8}{row['protocol']:<7}{row['host']:<28}{row['port']:<5}{row['path']:<35}{row['query']}")

    # 统计输出
    print("\n--------统计结果--------")
    print(f"总记录数：{len(parse_result)}")
    print("\n各IP访问次数：")
    for ip,num in ip_count.most_common():
        print(f"  {ip}：{num}次")
    print("\n状态码统计：")
    for code,num in status_count.items():
        print(f"  {code}：{num}次")

if __name__ == "__main__":
    task4()

