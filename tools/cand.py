import json,re,glob
d=json.load(open('/tmp/w/data.json'))
used=set()
used={x['h'] for L in d['LESSONS'] for x in L['phrases'] if L.get('gt')}
for f in glob.glob('/tmp/h4[abc]/les.js'):
  for l in open(f):
    m=re.match(r"^\{s:'([^ ':]+):[^ ']+',vi:",l)
    if m: used.add(m.group(1))
C="""16 计划 取消 并且 说不定 却 安排 推迟 航班 改变 预订 估计 意外 临时 提前 顺利 仍然 堵车 准确 误会 失败 成功 按照 日程 假期 签证 行李箱 情况 原来 本来 来得及
17 表扬 批评 连 减肥 肌肉 出汗 散步 羽毛球 网球 乒乓球 输 赢 教练 动作 标准 进步 体育馆 积极 懒 力气 速度 偶尔 健身房 身材 年轻 结实 精神 规律 习惯
18 到底 然而 科技 发明 技术 信息 密码 复印 打印 传真 软件 智能 数字 联系 互联网 浏览 下载 功能 节省 距离 网站 充电 屏幕 电子邮件 方便 普及 视频 支付 现金 银行卡 速度 发展
19 棒 遍 演出 表演 观众 鼓掌 合作 配合 互相 排练 舞台 主持人 获得 奖 勇敢 积累 讨论 志愿者 熟练 演员 弹钢琴 精彩 骄傲 鼓励 失误 节目 团队 成员 优点 缺点 经验
20 难道 否则 小说 杂志 作者 阅读 内容 页 文章 语言 知识 有趣 无聊 翻译 理解 印象 感觉 书架 推荐 读者 部 博士 硕士 图书馆 借 还 厚 薄 故事 作家 诗 页数 认真"""
for line in C.split('\n'):
  p=line.split(); print(p[0],' '.join(w for w in p[1:] if w not in used))
