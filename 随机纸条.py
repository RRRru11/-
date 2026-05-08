import tkinter as tk
import random
import sys
import math


# 随机颜色
def random_color():
    r = random.randint(80, 255)
    g = random.randint(80, 255)
    b = random.randint(80, 255)
    return f'#{r:02x}{g:02x}{b:02x}'


# 随机文案（改为列表，否则 random.choice 会报错）
text_list = [
    "冲！",
    "加油！",
    "你超棒！",
    "稳赢！",
    "必胜！",
    "冲鸭！",
    "超赞！",
    "牛哇！",
    "好样的！",
    "绝绝子！",
    "没问题！",
    "继续冲！",
    "超厉害！",
    "稳住！",
    "别慌！",
    "往前冲！",
    "干就完了！",
    "冲就对了！",
    "你可以的！",
    "你超牛的！",
    "全力以赴！",
    "元气满满！",
    "今天也超棒！",
    "再坚持下！",
    "好运加满！",
    "快乐翻倍！",
    "万事顺意！",
    "只管往前！",
    "步步生花！",
    "天天向上！",
    "未来可期！",
    "顶峰相见！",
    "逢考必过！",
    "升职加薪！",
    "事事顺心！",
    "天天开心！",
    "努力发光！",
    "保持热爱！",
    "奔赴山海！",
    "人间值得！",
    "步履不停！",
    "向阳而生！",
    "逆风翻盘！",
    "前程似锦！",
    "平安喜乐！",
    "得偿所愿！",
    "万事胜意！",
    "一路生花！",
    "闪闪发光！",
    "再接再厉！",
    "勇往直前！",
    "无所畏惧！",
    "乘风破浪！",
    "披荆斩棘！",
    "好运爆棚！",
    "惊喜不断！",
    "今日超棒！",
    "继续发光！",
    "不负热爱！",
    "一切顺利！",
    "学习开挂！",
    "搞钱顺利！",
    "太优秀啦！",
    "一定可以！",
    "永不言弃！",
    "人间清醒！",
    "状态超棒！",
    "今日满分！",
    "继续加油！",
    "你超耀眼！",
    "未来闪闪发光！"
]


# ESC退出所有
def exit_all(event):
    sys.exit()


# 爱心生成（修复了函数名大小写和公式计算）
def heart_points(n):
    points = []
    for i in range(n):
        # 修复了公式：将 1/n 改为 i/n，否则所有点都一样
        t = math.pi * 2 * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        # 调整了缩放和偏移量，让爱心在屏幕上显示更居中
        px = int(x * 20 + 960 / 2)
        py = int(-y * 20 + 540 / 2)
        points.append((px, py))
    return points


# 生成12个爱心坐标
heart_pos = heart_points(12)

# 创建窗口
windows = []
for i in range(12):
    win = tk.Tk()
    win.title("❤️")
    win.geometry("210x95")
    win.config(bg=random_color())

    # 文字
    text = random.choice(text_list)
    tk.Label(
        win,
        text=text,
        font=("微软雅黑", 14, "bold"),
        bg=win["bg"],
        fg="white"
    ).pack(expand=True)

    # 先随机位置出现（修复了 randint 的语法错误）
    x_rand = random.randint(50, 1100)
    y_rand = random.randint(50, 600)
    win.geometry(f"210x95+{x_rand}+{y_rand}")

    # 绑定ESC退出
    win.bind("<Escape>", exit_all)
    windows.append((win, heart_pos[i]))

# 移动到爱心位置
for win, pos in windows:
    x, y = pos
    win.geometry(f"210x95+{x}+{y}")

# 循环
for win, _ in windows:
    win.mainloop()