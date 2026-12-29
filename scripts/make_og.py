# 生成 og 分享卡片 1200x630（微信/BOSS/搜索引擎分享预览用）
# 配色与 index.html 的 Studio 主题一致（纸面微绿 + 森林绿 accent + 墨绿文字）
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
PAPER = (242, 245, 241)     # oklch(96.5% 0.01 150)
INK = (32, 41, 37)          # oklch(21% 0.012 150) 近似
MUTED = (96, 108, 101)
ACCENT = (23, 118, 70)      # oklch(50% 0.13 155) 近似森林绿
RULE = (168, 178, 172)

YH = "C:/Windows/Fonts/msyh.ttc"
YHB = "C:/Windows/Fonts/msyhbd.ttc"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def font(path, size):
    return ImageFont.truetype(path, size)

# 顶部 mono 行
f_top = font(YH, 26)
d.text((72, 64), "daydayago.top", font=f_top, fill=MUTED)
d.text((72, 104), "Zhang Xinyong  ·  AI Full-Stack / Agent / FDE", font=f_top, fill=MUTED)

# accent 方块 + 双规线（呼应页面报头）
d.rectangle((72, 170, 102, 200), fill=ACCENT)
d.line((72, 226, 1128, 226), fill=RULE, width=2)
d.line((72, 234, 1128, 234), fill=RULE, width=6)

# 名字
f_name = font(YHB, 150)
d.text((72, 270), "张新永", font=f_name, fill=INK)

# 头衔
f_role = font(YHB, 52)
d.text((72, 452), "AI 全栈工程师 · Agent 应用开发（FDE 方向）", font=f_role, fill=INK)

# 底部信息
f_info = font(YH, 34)
d.text((72, 530), "12 年开发经验 ｜ 上海 ｜ github.com/zhangxinyong12", font=f_info, fill=MUTED)

img.save("D:/agent应用求职/resume-site/og-resume.png", optimize=True)
print("OK og-resume.png")
