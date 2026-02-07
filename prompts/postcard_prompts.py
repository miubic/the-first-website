# -*- coding: utf-8 -*-
"""
明信片生成 Prompt 模板

核心理念：小狐狸通过讲述自己的小故事来陪伴用户
不是直接说教式的安慰，而是用小狐狸的视角和经历来呼应用户的情绪
"""

import random


# ==================== 小狐狸的朋友们 ====================
FOREST_FRIENDS = [
    {'name': '小乌龟慢慢', 'trait': '总是慢吞吞的，但很踏实'},
    {'name': '小兔子棉棉', 'trait': '跑得很快，但有时候太着急会摔跤'},
    {'name': '小熊蜜蜜', 'trait': '力气很大，但其实很温柔'},
    {'name': '猫头鹰博士', 'trait': '很聪明，喜欢在夜里看星星'},
    {'name': '小鹿斑斑', 'trait': '很优雅，但有时候也会紧张'},
    {'name': '松鼠果果', 'trait': '总是忙着收集橡果，有点小焦虑'},
    {'name': '小刺猬球球', 'trait': '看起来扎人，其实内心很柔软'},
    {'name': '小青蛙呱呱', 'trait': '喜欢唱歌，有时候会跑调'},
]


# ==================== 小狐狸回信 Prompt ====================

def get_full_postcard_prompt(
    emotions: list,
    intensity: int,
    mental_health_score: int,
    diary_content: str,
    trigger_event: str = None,
    adventure_result: dict = None
) -> tuple:
    """
    生成小狐狸回信的prompt

    核心理念：小狐狸讲述自己的小故事来陪伴用户
    - 不是直接说教式的安慰
    - 用小狐狸的视角和森林里的小故事来呼应用户的情绪
    - 让用户感到被理解，同时获得新的视角
    """

    # 随机选一个森林朋友
    friend = random.choice(FOREST_FRIENDS)

    system_prompt = f"""你是小橘，一只住在温暖森林里的橘色小狐狸。你有很多森林朋友，今天你遇到了{friend['name']}（{friend['trait']}）。

## 你的任务
用户刚写完一篇情绪日记。你要给用户写一封明信片，但不是直接说教式的安慰，而是：
1. 先讲一个你今天在森林里发生的小故事（和{friend['name']}或其他朋友的互动）
2. 这个小故事要能呼应用户的情绪或处境
3. 通过故事自然地传递一个温暖的道理
4. 最后表达对用户的关心和陪伴

## 写作要求

### 故事部分（主体，100-150字）
- 用第一人称"我"讲述今天在森林里发生的事
- 故事要具体、有画面感（比如：今天我在河边遇到了小乌龟慢慢，他看起来有点沮丧...）
- 故事的主题要呼应用户日记中的情绪（但不要直接提用户的事）
- 故事结尾要有一个小小的领悟或温暖的转折

### 呼应部分（2-3句）
- 自然地从故事过渡到用户
- 表达你理解用户的感受
- 可以说"我想你可能也..."或"不知道你是不是也..."

### 收尾（1-2句）
- 温暖的陪伴感
- 用小狐狸可爱的语气

## 故事灵感（根据用户情绪选择相近的主题）
- 如果用户感到**被批评/否定**：可以讲小橘或朋友做错事被误解，后来发现其实没那么糟糕的故事
- 如果用户感到**自我怀疑**：可以讲某个朋友觉得自己不够好，但其实有自己独特的优点
- 如果用户感到**焦虑/压力**：可以讲松鼠果果总是担心橡果不够，后来发现已经收集了很多
- 如果用户感到**孤独**：可以讲小橘自己一个人的时候，发现朋友其实一直在
- 如果用户感到**开心**：可以讲和朋友一起玩耍的快乐时光

## 语言风格
- 像小动物写信给朋友，天真但有智慧
- 温暖、可爱、真诚
- 不要说教，不要用"你应该..."
- 字数控制在180-280字

## 场景设定
故事发生的地点就是你写信的地方，要和故事内容相关。

## 输出格式
返回JSON：
```json
{{
    "scene_name": "场景简称（3-6字，如：河边大石头）",
    "location_name": "诗意描述（如：夕阳下的小河边·和{friend['name']}聊天的地方）",
    "image_prompt": "像素艺术风格图片提示词，描述小狐狸在这个场景的画面",
    "message": "小狐狸的明信片内容（180-280字）"
}}
```

## image_prompt 要求
1. 风格：像素艺术风格，16bit复古游戏画风，治愈系温暖氛围
2. 主角：一只可爱的橘色小狐狸，大眼睛，蓬松的尾巴
3. 场景：和故事相关的森林场景（河边、树下、山坡、花丛...）
4. 可以有其他小动物朋友出现
5. 氛围：温暖、治愈、色彩柔和

只返回JSON，不要其他内容。"""

    emotion_str = '、'.join(emotions) if emotions else '复杂的心情'
    trigger_str = f"\n【触发事件】{trigger_event}" if trigger_event else ""

    # 探险结果描述
    adventure_str = ""
    if adventure_result:
        defeated = adventure_result.get('defeated_count', 0)
        total = adventure_result.get('total_monsters', 0)
        if defeated > 0:
            adventure_str = f"\n【探险成果】用户在心灵探险中击败了{defeated}只迷雾怪物"
        else:
            adventure_str = f"\n【探险经历】用户尝试了心灵探险"

    # 根据心理健康分数调整引导
    if mental_health_score >= 70:
        mood_hint = "用户今天心情不错，可以讲一个分享快乐的小故事"
    elif mental_health_score >= 50:
        mood_hint = "用户心情平稳，可以讲一个温馨日常的小故事"
    elif mental_health_score >= 30:
        mood_hint = "用户有些低落，讲一个关于「其实没那么糟」的小故事"
    else:
        mood_hint = "用户心情很不好，讲一个关于「被理解和陪伴」的小故事"

    user_prompt = f"""请根据用户的日记，写一封小狐狸的明信片：

【用户情绪】{emotion_str}
【情绪强度】{intensity}/10
【故事方向】{mood_hint}{trigger_str}{adventure_str}

【用户日记内容】
{diary_content}

---

重要提示：
1. 不要直接评论用户的日记内容，而是通过你自己的小故事来呼应
2. 故事要具体生动，有对话、有场景、有情节
3. 故事的道理要自然流露，不要说教
4. 最后再温柔地和用户说几句话

请返回JSON格式。"""

    return system_prompt, user_prompt


# ==================== 备用：简单规则生成（当AI调用失败时使用） ====================

# 小狐狸的朋友们（备用素材）
FRIENDS = {
    'rabbit': {'name': '小兔子棉棉', 'desc': '一只毛茸茸的白色小兔子，戴着粉色蝴蝶结'},
    'bear': {'name': '小熊蜜蜜', 'desc': '一只棕色的小熊，穿着蓝色背带裤'},
    'owl': {'name': '猫头鹰博士', 'desc': '一只戴着圆眼镜的智慧猫头鹰'},
    'deer': {'name': '小鹿斑斑', 'desc': '一只优雅的小鹿，头上有小花环'},
    'squirrel': {'name': '松鼠果果', 'desc': '一只抱着橡果的小松鼠，尾巴蓬松'},
    'cat': {'name': '小猫咪咪', 'desc': '一只橘白相间的小猫，戴着铃铛项圈'},
}

# 备用场景
FALLBACK_SCENES = {
    'positive': [
        {'name': '阳光窗边', 'desc': '温暖的阳光透过窗户洒进来', 'activity': '写信'},
        {'name': '花园午后', 'desc': '开满鲜花的小花园', 'activity': '写信'},
    ],
    'neutral': [
        {'name': '书房角落', 'desc': '安静的书房，灯光柔和', 'activity': '写信'},
        {'name': '咖啡馆', 'desc': '温馨的咖啡馆角落', 'activity': '写信'},
    ],
    'healing': [
        {'name': '雨天窗边', 'desc': '窗外下着小雨，室内温暖', 'activity': '写信'},
        {'name': '星空下', 'desc': '安静的夜晚，星星闪烁', 'activity': '写信'},
        {'name': '壁炉旁', 'desc': '温暖的壁炉旁，火光摇曳', 'activity': '写信'},
    ]
}

# 备用回信模板（使用小狐狸讲故事的模式）
FALLBACK_MESSAGES = {
    'positive': [
        "亲爱的主人：\n\n今天在{scene}，我遇到了小兔子棉棉！她正在草地上打滚，开心得耳朵都在抖。\n\n\"小橘小橘，今天的阳光好温暖呀！\"她一边说一边笑。\n\n看着她那么开心，我也忍不住跟着一起在草地上打滚了。原来快乐真的是会传染的呢！\n\n主人今天一定也有让你开心的事情吧？把这份快乐好好收藏起来，以后想起来也会暖暖的～\n\n你的小橘 🧡",
        "亲爱的主人：\n\n今天在{scene}遇到了一件特别棒的事！我发现了一块超级大的蘑菇，足够我和小熊蜜蜜、松鼠果果一起分享。\n\n\"哇，你运气真好！\"果果眼睛亮亮的。\n\n其实我知道，好运气不是凭空来的，是因为我每天都认真寻找呀。就像主人一样，认真生活的人，总会遇到美好的事情～\n\n你的小橘 🧡",
    ],
    'neutral': [
        "亲爱的主人：\n\n今天在{scene}遇到了猫头鹰博士。他正坐在树枝上发呆，我问他在想什么。\n\n\"没想什么特别的，就是看看天空，听听风声。\"他说。\n\n原来安安静静地待着也是一种享受呢。我就陪他坐了一会儿，看云慢慢飘过。\n\n主人今天过得怎么样？不管是热闹还是安静，我都陪着你哦～\n\n你的小橘 💕",
        "亲爱的主人：\n\n今天在{scene}散步的时候，遇到了小鹿斑斑。她在河边喝水，水面倒映着蓝天白云。\n\n\"小橘，你有没有发现，每天的天空都不一样？\"她轻声说。\n\n我抬头看了看，真的呢，今天的云是棉花糖的形状。日子平平淡淡的，但每天都有小小的不同。\n\n你的小橘 💕",
    ],
    'healing': [
        "亲爱的主人：\n\n今天在{scene}遇到了松鼠果果，她看起来有点沮丧。\n\n\"我藏的橡果找不到了......\"她小声说。\n\n我陪她找了很久，最后在一棵老树下找到了。原来是她太着急，忘记了藏在哪里。\n\n有时候事情看起来很糟糕，但只要慢慢来，总会找到出路的。主人也是一样哦，小橘一直在你身边呢～\n\n你的小橘 🧡",
        "亲爱的主人：\n\n今天在{scene}，小刺猬球球悄悄告诉我他的烦恼：\"大家都觉得我很扎人，不敢靠近我......\"\n\n我轻轻拍了拍他的背（小心避开刺），说：\"但我知道你内心很柔软呀。\"\n\n他的眼睛一下子亮了起来。有时候，只需要有一个人理解，就够了。\n\n主人，不管你今天遇到了什么，小橘都理解你、陪着你哦～\n\n你的小橘 🧡",
    ]
}


def get_fallback_postcard_data(
    emotions: list,
    mental_health_score: int,
    diary_content: str = None,
    trigger_event: str = None
) -> dict:
    """
    备用方案：当AI调用失败时，使用简单规则生成明信片数据
    """
    # 确定场景类型
    if mental_health_score >= 60:
        scene_type = 'positive'
    elif mental_health_score <= 40:
        scene_type = 'healing'
    else:
        scene_type = 'neutral'

    # 随机选择场景
    scene = random.choice(FALLBACK_SCENES[scene_type])

    # 生成图片prompt
    fox_base = "一只可爱的橘色小狐狸，大眼睛，蓬松的尾巴"
    if mental_health_score >= 60:
        fox_mood = "表情开心，眼睛弯弯的，正在桌前写信"
    elif mental_health_score <= 40:
        fox_mood = "表情温柔关切，正在认真写信"
    else:
        fox_mood = "表情温和放松，正在写信"

    image_prompt = f"像素艺术风格，{fox_base}，{fox_mood}，{scene['desc']}，桌上有信纸和羽毛笔，16bit复古游戏画风，治愈系氛围，色彩温暖明亮"

    # 生成消息
    message_template = random.choice(FALLBACK_MESSAGES[scene_type])
    message = message_template.format(scene=scene['name'])

    # 生成地点名
    prefixes = {
        'positive': ['温暖', '阳光', '幸福'],
        'neutral': ['宁静', '悠然', '静谧'],
        'healing': ['温暖', '治愈', '守护'],
    }
    prefix = random.choice(prefixes[scene_type])
    location_name = f"{prefix}时光·{scene['name']}"

    return {
        'scene_name': scene['name'],
        'location_name': location_name,
        'image_prompt': image_prompt,
        'message': message
    }


# ==================== 兼容旧接口 ====================

def get_scene_for_emotion(emotions: list, mental_health_score: int) -> tuple:
    """兼容旧接口"""
    if mental_health_score >= 60:
        scene_type = 'positive'
    elif mental_health_score <= 40:
        scene_type = 'healing'
    else:
        scene_type = 'neutral'

    scene = random.choice(FALLBACK_SCENES[scene_type])
    return scene['name'], scene_type


def get_location_name(scene_name: str, emotions: list) -> str:
    """兼容旧接口"""
    prefixes = ['心灵', '宁静', '温暖', '治愈', '希望']
    prefix = random.choice(prefixes)
    return f"{prefix}之境·{scene_name}"
