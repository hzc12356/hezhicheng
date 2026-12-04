import re

def task3():
    text = """同学们，注意了！  第 8 次实验	需要自带电脑，机房  A305。
【广告】  加微信 abc12345  免费领取  Python 全套视频，限时 3 天！！！
我今天	在图书馆  自习，  没看到  那道  正则题。
	【广告】代考、代写  课程作业，价格面议，联系 QQ 123456789
　　【广告】兼职刷单   日结工资   点击链接   即可报名
老师说，    正则表达式    其实    就是    一种    描述    字符串    规则    的    语言。
【广告】加微信  xyz888   免费领取 4 套真题
　这个 问题 我 也 不会， 求 大佬 指点。
【广告】点击链接 http://spam.example.com   领取优惠券，代写 论文 也可咨询。
实验报告   请交到   ftp 服务器，文件名  不要用中文。
	　     
今天的   天气  不错，   适合去操场跑步。
【广告】兼职刷单 一单 30 元，加微信 详聊
本题的 正则  写法  参见  教材 第 8 章。"""

    print("========原始文本========")
    print(text)
    print("\n========处理后文本（敏感词替换+空白压缩）========")

    # 1.敏感词列表
    sensitive_words = ["代考", "代写", "刷单", "加微信", "免费领取", "点击链接"]
    # 拼接正则，re.escape处理特殊字符
    sensitive_pattern = "|".join(re.escape(word) for word in sensitive_words)
    # re.sub 敏感词替换为 **
    text_step1 = re.sub(sensitive_pattern, "**", text)

    # 2.空白压缩：将空格、制表符\t、全角空格\u3000 多个压缩成1个空格，保留换行\n
    # [ \t\u3000] 匹配各类水平空白，不匹配换行
    text_step2 = re.sub(r"[ \t\u3000]+", " ", text_step1)
    # 去掉每行行首、行尾多余空格
    text_step3 = re.sub(r"^ | $", "", text_step2, flags=re.MULTILINE)
    # 将连续多个空行压缩成一个空行
    text_final = re.sub(r"\n{2,}", "\n", text_step3)

    print(text_final)


if __name__ == "__main__":
    task3()
