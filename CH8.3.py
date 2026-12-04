import re
text = open("data/03_违规留言.txt", encoding="utf-8").read()

# ① 整行删除广告留言（多行模式下 ^...$ 按行走）
no_ad = re.sub(r"^.*【广告】.*$", "", text, flags=re.M)

# ② 敏感词打码，保留原长度
sensitive = ["代考", "代写", "刷单", "兼职", "微信", "免费领取", "点击链接"]
pattern = "|".join(map(re.escape, sensitive))
masked = re.sub(pattern, lambda m: "*" * len(m.group()), no_ad)

# ③ 空白压缩：行内先压缩，再处理行首尾与多空行
clean = re.sub(r"[ \t\u3000\u00a0]+", " ", masked)   # 注意 \u3000 全角空格
clean = re.sub(r" *\n *", "\n", clean)
clean = re.sub(r"\n{2,}", "\n", clean).strip()
