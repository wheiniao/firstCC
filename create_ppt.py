from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Colors
PRIMARY = RGBColor(231, 76, 60)      # 番茄红
SECONDARY = RGBColor(46, 204, 113)   # 绿色
DARK = RGBColor(26, 26, 46)          # 深蓝黑
WHITE = RGBColor(255, 255, 255)
GRAY = RGBColor(160, 160, 160)

def add_title_slide(prs, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
    # Title
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.3), Inches(1.5))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    # Subtitle
    txBox2 = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(12.3), Inches(1))
    tf2 = txBox2.text_frame
    p2 = tf2.paragraphs[0]
    p2.text = subtitle
    p2.font.size = Pt(28)
    p2.font.color.rgb = GRAY
    p2.alignment = PP_ALIGN.CENTER
    return slide

def add_section_slide(prs, title, color=PRIMARY):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    # Colored bar at top
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    # Title
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.3), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    return slide

def add_content_slide(prs, title, bullets, color=PRIMARY):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    # Title bar
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.3), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Content
    txBox2 = slide.shapes.add_textbox(Inches(0.7), Inches(1.5), Inches(12), Inches(5.5))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True

    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf2.paragraphs[0]
        else:
            p = tf2.add_paragraph()
        p.text = "• " + bullet
        p.font.size = Pt(22)
        p.font.color.rgb = WHITE
        p.space_after = Pt(12)
    return slide

def add_two_column_slide(prs, title, left_title, left_items, right_title, right_items, color=PRIMARY):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    # Title bar
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.3), Inches(0.8))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = WHITE

    # Left column title
    txBoxL = slide.shapes.add_textbox(Inches(0.5), Inches(1.4), Inches(5.8), Inches(0.5))
    tfL = txBoxL.text_frame
    pL = tfL.paragraphs[0]
    pL.text = left_title
    pL.font.size = Pt(24)
    pL.font.bold = True
    pL.font.color.rgb = SECONDARY

    # Left items
    txBoxL2 = slide.shapes.add_textbox(Inches(0.5), Inches(2.0), Inches(5.8), Inches(5))
    tfL2 = txBoxL2.text_frame
    tfL2.word_wrap = True
    for i, item in enumerate(left_items):
        p = tfL2.paragraphs[0] if i == 0 else tfL2.add_paragraph()
        p.text = "• " + item
        p.font.size = Pt(18)
        p.font.color.rgb = WHITE
        p.space_after = Pt(8)

    # Right column title
    txBoxR = slide.shapes.add_textbox(Inches(6.8), Inches(1.4), Inches(5.8), Inches(0.5))
    tfR = txBoxR.text_frame
    pR = tfR.paragraphs[0]
    pR.text = right_title
    pR.font.size = Pt(24)
    pR.font.bold = True
    pR.font.color.rgb = SECONDARY

    # Right items
    txBoxR2 = slide.shapes.add_textbox(Inches(6.8), Inches(2.0), Inches(5.8), Inches(5))
    tfR2 = txBoxR2.text_frame
    tfR2.word_wrap = True
    for i, item in enumerate(right_items):
        p = tfR2.paragraphs[0] if i == 0 else tfR2.add_paragraph()
        p.text = "• " + item
        p.font.size = Pt(18)
        p.font.color.rgb = WHITE
        p.space_after = Pt(8)

    return slide

# ========== SLIDES ==========

# Slide 1: Title
add_title_slide(prs, "AI赛道变现指南", "宠物 & 绘本两大方向")

# Slide 2: 核心优势
add_content_slide(prs, "核心优势", [
    "低风险 + 高情绪价值 + AI特别适合做",
    "不需要你特别会拍摄",
    "用AI就能完成大部分生产",
    "非常适合个人工作室"
])

# Slide 3: 目录
slide = prs.slides.add_slide(prs.slide_layouts[6])
txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12.3), Inches(1))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "目录"
p.font.size = Pt(44)
p.font.bold = True
p.font.color.rgb = PRIMARY

items = [
    "一、AI宠物工作室（强烈推荐）",
    "二、AI儿童绘本（未来很大）",
    "三、IP化运营（核心重点）",
    "四、变现路径（7个阶段）",
    "五、选择建议",
    "六、起步建议"
]
txBox2 = slide.shapes.add_textbox(Inches(1), Inches(1.8), Inches(11), Inches(5))
tf2 = txBox2.text_frame
for i, item in enumerate(items):
    p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
    p.text = item
    p.font.size = Pt(28)
    p.font.color.rgb = WHITE
    p.space_after = Pt(20)

# Slide 4: Section - AI宠物工作室
add_section_slide(prs, "一、AI宠物工作室", PRIMARY)

# Slide 5: 为什么选择宠物
add_content_slide(prs, "为什么选择宠物？", [
    "肖像风险低 - 不涉及真实人物",
    "平台限制少 - 传播限制少",
    "情绪价值高 - 宠物主愿意付费",
    "容易传播 - 宠物内容天然高互动"
])

# Slide 6: 能做什么 - 三大方向
add_two_column_slide(prs, "AI宠物能做什么",
    "1. 拟人化（最火）", [
        "猫变成黑帮大佬",
        "柴犬变成上班族",
        "金毛变成骑士",
        "宠物穿西装/当厨师",
        "海外标签: pet humanization"
    ],
    "2. 短视频（容易起号）", [
        "\"如果我家猫会说话\"",
        "\"我家狗的一天\"",
        "宠物拟人电影感",
        "点赞率高、分享率高",
        "平台爱推"
    ], PRIMARY)

# Slide 7: 宠物纪念
add_content_slide(prs, "3. AI宠物纪念（高客单）", [
    "场景：宠物去世后，主人特别想留念",
    "你能做：AI宠物纪念视频、天堂主题、回忆动画、宠物绘本",
    "海外付费意愿：$50~300（情绪消费）"
])

# Slide 8: 盈利模式
add_two_column_slide(prs, "盈利模式",
    "变现方式", [
        "定制单：图片$39-199",
        "视频$99-599",
        "模板批量化（真正赚钱）",
        "固定风格：黑帮/迪士尼/吉卜力",
        "TikTok引流私信成交"
    ],
    "关键点", [
        "\"宠物人格化\" > 技术",
        "真正爆的不是：猫咪高清",
        "而是：猫像人一样",
        "用户觉得\"这是我家孩子\"",
        "情绪价值极强"
    ], PRIMARY)

# Slide 9: Section - AI儿童绘本
add_section_slide(prs, "二、AI儿童绘本", SECONDARY)

# Slide 10: 为什么适合AI
add_content_slide(prs, "为什么适合AI？", [
    "AI天然适合：插画生成、故事创作、配音合成、动画制作",
    "以前成本高：画师+编剧+动画+配音+出版",
    "现在AI大幅自动化，一个人也能持续生产"
])

# Slide 11: 三大方向
add_two_column_slide(prs, "AI儿童绘本能做什么",
    "1. 定制绘本", [
        "用户提交：孩子名字+照片+性格",
        "生成：《小明的太空冒险》",
        "《Emma and the Magic Moon》",
        "情绪价值：孩子成为故事主角"
    ],
    "2. 睡前故事账号", [
        "平台：TikTok/YouTube",
        "标签：bedtime stories/kids animation",
        "AI已能自动化：写故事+插图+配音+动画",
        "流量稳定、可重复观看"
    ], SECONDARY)

# Slide 12: 教育绘本
add_content_slide(prs, "3. AI教育绘本（长期价值最大）", [
    "内容方向：英语、数学、情绪管理、安全知识",
    "未来很值钱：家长愿意长期付费"
])

# Slide 13: Section - IP化运营
add_section_slide(prs, "三、IP化运营", RGBColor(52, 152, 219))

# Slide 14: 什么是IP
add_content_slide(prs, "什么是IP？", [
    "IP不是\"版权\"那么简单",
    "IP真正的意思：用户会记住一个角色",
    "例如：Peppa Pig / Doraemon / Elsa",
    "用户记住的不是\"某一集\"，而是这个角色本身"
])

# Slide 15: 为什么AI绘本容易做IP
add_content_slide(prs, "为什么AI绘本容易做IP？", [
    "AI特别适合：\"重复稳定地产内容\"",
    "以前：画师换了，角色容易崩",
    "现在：可以固定角色长相、服装、色调、世界观、镜头风格",
    "持续出现的角色 = 有机会变成IP"
])

# Slide 16: IP结构公式
slide = prs.slides.add_slide(prs.slide_layouts[6])
txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12.3), Inches(1))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "IP结构公式"
p.font.size = Pt(44)
p.font.bold = True
p.font.color.rgb = RGBColor(52, 152, 219)

# Formula box
shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(3.5), Inches(1.8), Inches(6.3), Inches(1.2))
shape.fill.solid()
shape.fill.fore_color.rgb = PRIMARY
txBox2 = slide.shapes.add_textbox(Inches(3.5), Inches(1.9), Inches(6.3), Inches(1))
tf2 = txBox2.text_frame
p2 = tf2.paragraphs[0]
p2.text = "IP = 世界观 + 固定角色 + 持续故事"
p2.font.size = Pt(28)
p2.font.bold = True
p2.font.color.rgb = WHITE
p2.alignment = PP_ALIGN.CENTER

# Example
txBox3 = slide.shapes.add_textbox(Inches(1), Inches(3.5), Inches(11), Inches(3.5))
tf3 = txBox3.text_frame
p3 = tf3.paragraphs[0]
p3.text = "示例："
p3.font.size = Pt(24)
p3.font.bold = True
p3.font.color.rgb = SECONDARY

examples = [
    "世界观：森林小镇",
    "角色：阿布（狐狸，胆小但善良）| 糖糖（兔子，活泼）| 熊叔叔（嘴硬心软）",
    "持续更新小故事 → 用户开始等更新、收藏角色、记住名字"
]
for ex in examples:
    p = tf3.add_paragraph()
    p.text = ex
    p.font.size = Pt(20)
    p.font.color.rgb = WHITE
    p.space_after = Pt(12)

# Slide 17: Section - 变现路径
add_section_slide(prs, "四、变现路径", RGBColor(155, 89, 182))

# Slide 18: 7个阶段概览
slide = prs.slides.add_slide(prs.slide_layouts[6])
txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(12.3), Inches(1))
tf = txBox.text_frame
p = tf.paragraphs[0]
p.text = "变现7阶段"
p.font.size = Pt(44)
p.font.bold = True
p.font.color.rgb = RGBColor(155, 89, 182)

stages = [
    ("第一阶段", "短视频流量变现", "最快"),
    ("第二阶段", "卖电子绘本", "适合个人"),
    ("第三阶段", "定制绘本", "利润高"),
    ("第四阶段", "会员订阅", "真正稳定"),
    ("第五阶段", "YouTube Kids", "长期大钱"),
    ("第六阶段", "实体化", "IP开始值钱"),
    ("第七阶段", "AI互动", "未来方向"),
]

for i, (stage, content, note) in enumerate(stages):
    col = i % 2
    row = i // 2
    x = 0.5 + col * 6.5
    y = 1.5 + row * 1.5

    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(6), Inches(1.2))
    shape.fill.solid()
    shape.fill.fore_color.rgb = PRIMARY if i % 2 == 0 else SECONDARY

    txBox2 = slide.shapes.add_textbox(Inches(x+0.2), Inches(y+0.1), Inches(5.6), Inches(1))
    tf2 = txBox2.text_frame
    p2 = tf2.paragraphs[0]
    p2.text = f"{stage}：{content}"
    p2.font.size = Pt(20)
    p2.font.bold = True
    p2.font.color.rgb = WHITE

# Slide 19: 阶段详解1-3
add_two_column_slide(prs, "变现阶段 1-3",
    "第一阶段：短视频", [
        "角色每天发30秒睡前故事",
        "发：TikTok/YouTube Shorts/小红书/抖音",
        "赚钱：平台分成+广告+私域引流"
    ],
    "第二阶段：电子绘本", [
        "PDF绘本：《阿布的100个睡前故事》",
        "睡前音频、可打印绘本",
        "家长买的是\"省事+陪伴\""
    ], RGBColor(155, 89, 182))

# Slide 20: 阶段详解4-5
add_two_column_slide(prs, "变现阶段 4-5",
    "第四阶段：会员订阅", [
        "\"每日睡前故事\"",
        "每天更新：音频+故事+插图",
        "孩子形成\"睡前依赖\"",
        "长期复购"
    ],
    "第五阶段：YouTube Kids", [
        "儿童内容观看时长非常高",
        "孩子会循环看、重复看、自动播放",
        "量起来后广告收益非常稳定"
    ], RGBColor(155, 89, 182))

# Slide 21: 阶段详解6-7
add_two_column_slide(prs, "变现阶段 6-7",
    "第六阶段：实体化", [
        "印刷绘本（亚马逊KDP）",
        "玩偶（如阿布毛绒玩具）",
        "文具（水杯/贴纸/书包）"
    ],
    "第七阶段：AI互动", [
        "孩子能和阿布聊天",
        "讲故事/安慰孩子/教英语",
        "变成\"AI儿童陪伴\""
    ], RGBColor(155, 89, 182))

# Slide 22: Section - 选择建议
add_section_slide(prs, "五、选择建议", RGBColor(230, 126, 34))

# Slide 23: 选择建议
add_two_column_slide(prs, "两个方向怎么选？",
    "快速起量 → AI宠物", [
        "更容易爆",
        "平台限制少",
        "视频传播强",
        "更适合TikTok"
    ],
    "长期品牌化 → AI儿童绘本", [
        "可做IP",
        "生命周期长",
        "更容易产品化"
    ], RGBColor(230, 126, 34))

# Slide 24: 最理想玩法
add_content_slide(prs, "最理想玩法：两个结合", [
    "例如《会说话的小柴犬》",
    "能做短视频、做绘本、做故事、做动画",
    "不要一开始就接所有单",
    "先做一个固定风格账号：AI宠物电影宇宙 / AI萌宠日记 / AI bedtime story",
    "AI时代最值钱的是\"风格化\"，不是\"啥都能做\""
])

# Slide 25: Section - 起步建议
add_section_slide(prs, "六、起步建议", RGBColor(241, 196, 15))

# Slide 26: 核心总结
add_content_slide(prs, "核心总结", [
    "普通接单：每次都重新赚钱，做完就结束",
    "IP运营：以前的内容不断累积价值，角色持续产生收益",
    "AI时代，真正稀缺的不是\"生成能力\"（因为大家都会）",
    "而是\"让用户记住的角色\""
])

# Slide 27: 当前最大机会
add_content_slide(prs, "当前最大机会", [
    "不是\"做大制作\"，而是\"陪伴型角色\"",
    "现在家长真正缺的不是\"高级动画\"，而是能长期陪伴孩子的内容",
    "普通AI视频：爆完就没了",
    "IP会积累：今天做第1集，半年后角色还在涨价值"
])

# Slide 28: Thank you
add_title_slide(prs, "谢谢", "AI赛道变现 · 宠物 & 绘本")

# Save
prs.save('D:/claude code/firstcc/AI赛道变现指南.pptx')
print('PPT已生成: D:/claude code/firstcc/AI赛道变现指南.pptx')