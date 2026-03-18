import json
import re

print("使用正則表達式優化話術表...")

# 讀取原始檔案
with open('yca_input.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"總共 {len(data)} 條話術")

# 定義基礎模板
base = {
    'istextmatch': True,
    'isdisplayname_match': False,
    'isstickerpacknamematch': False,
    'isregexmodel': True,
    'isignorecase': False,
    'isignoreadmin': False,
    'isignoreordinary_members': False,
    'reply_buttons': [],
    'delkeywordmsgtime': -1,
    'delreplymsg_time': -1,
    'isreplyconfirm': False,
    'limitsendertype': 'nothing',
    'limitsendertime': 0
}

outputs = []
start_id = 254

# 正則表達式模式用於分析話術內容
patterns = {
    # 帳號相關
    r'(账号|帐号|会员号|ID|登录)': ['账号', '会员号', 'ID', '登录'],
    r'(密码|忘记密码|修改密码)': ['密码', '忘记密码', '修改密码'],
    
    # 存款提款相關
    r'(存款|充值|到账|未到)': ['存款', '充值', '到账'],
    r'(提款|取款|出款|流水)': ['提款', '取款', '流水'],
    r'(流水.*未达到|无法取款)': ['流水不够', '无法取款', '为什么不能提款'],
    
    # 優惠相關
    r'(优惠|彩金|活动|礼金)': ['优惠', '彩金', '活动'],
    r'(首存|首充|首次存款)': ['首存优惠', '首次存款'],
    r'(生日.*礼金|生日.*优惠)': ['生日礼金', '生日优惠'],
    
    # 驗證相關
    r'(验证码|短信|收不到)': ['验证码', '收不到短信'],
    r'(二次验证|Google验证)': ['二次验证', 'Google验证'],
    
    # 遊戲相關
    r'(游戏|加载|卡住|打不开)': ['游戏问题', '加载不了', '卡住'],
    r'(体育|赛事|注单|比分)': ['体育', '注单', '比分'],
    r'(电子|老虎机|PG|CQ9|JDB)': ['电子游戏', '老虎机'],
    
    # 網站功能
    r'(网站|打不开|无法访问)': ['网站打不开', '无法访问'],
    r'(绑定|手机|邮箱|微信)': ['绑定', '手机绑定', '邮箱绑定'],
    r'(查询|记录|明细|报表)': ['查询', '记录', '明细'],
    
    # 客服相關
    r'(客服|联系不上|找不到)': ['客服', '联系不上'],
    r'(投诉|抱怨|不满意)': ['投诉', '抱怨'],
    
    # 其他
    r'(输钱|一直输|运气不好)': ['输钱', '一直输'],
    r'(作假|骗人|不公平)': ['作假', '骗人'],
    r'(退款|退钱)': ['退款', '退钱'],
}

# 分類映射（用於優化關鍵詞）
category_keywords = {
    '常用语': ['客服', '帮助', '协助'],
    '存款问题': ['存款', '充值', '到账'],
    '提款问题': ['提款', '取款', '流水'],
    '优惠相关': ['优惠', '彩金', '活动'],
    '帐号密码': ['账号', '密码', '登录'],
    '客诉抱怨': ['投诉', '抱怨', '不满意'],
    '体育相关': ['体育', '赛事', '注单'],
    '网站功能': ['网站', '功能', '绑定'],
    '游戏问题': ['游戏', '加载', '卡住'],
    '无法登录网站': ['登录', '打不开', '无法访问'],
    '防机器人机制': ['验证码', '图片验证'],
    '二次验证': ['二次验证', 'Google验证'],
    '客户端登录': ['客户端', 'APP'],
    '清除缓存': ['清除缓存', '卡顿'],
    '跳转到别网站': ['跳转', '劫持'],
}

# 處理每條話術
for item in data:
    category = item.get('分类', '')
    title = item.get('话术标题', '')
    answer = item.get('话术答案', '')
    
    # 初始化關鍵詞列表
    keywords = []
    
    # 1. 根據分類添加關鍵詞
    if category in category_keywords:
        keywords.extend(category_keywords[category])
    
    # 2. 使用正則表達式分析話術內容
    for pattern, word_list in patterns.items():
        if re.search(pattern, answer, re.IGNORECASE):
            keywords.extend(word_list)
    
    # 3. 分析話術標題
    title_words = re.findall(r'[\u4e00-\u9fff]+', title)  # 提取中文字詞
    keywords.extend(title_words)
    
    # 4. 去重並限制關鍵詞數量
    keywords = list(set(keywords))
    keywords = keywords[:5]  # 最多5個關鍵詞
    
    # 5. 生成關鍵詞字串（用空格分隔）
    key_word = ' '.join(keywords) if keywords else title
    
    # 6. 優化話術內容（清理格式）
    # 移除多餘的空格和換行
    cleaned_answer = re.sub(r'\n{3,}', '\n\n', answer)  # 多個換行變為兩個
    cleaned_answer = re.sub(r' {2,}', ' ', cleaned_answer)  # 多個空格變為一個
    
    # 建立輸出項目（包含分類）
    item_output = base.copy()
    item_output['id'] = start_id
    item_output['category'] = category  # 添加分類
    item_output['key_word'] = key_word
    item_output['reply_content'] = f'<code>{cleaned_answer}</code>'
    
    outputs.append(item_output)
    start_id -= 1

# 輸出 JSON
output_file = 'yca_optimized_with_category.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(outputs, f, ensure_ascii=False, indent=2)

print(f'已生成 {len(outputs)} 條記錄到 {output_file}')
print(f'最後一個 ID: {start_id + 1}')

# 統計分類
categories = {}
for item in outputs:
    cat = item['category']
    categories[cat] = categories.get(cat, 0) + 1

print("\n分類統計:")
for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
    print(f"  {cat}: {count} 條")

print("\n優化功能說明:")
print("1. ✅ 添加了分類欄位 (category)")
print("2. ✅ 使用正則表達式分析話術內容")
print("3. ✅ 根據分類預設關鍵詞")
print("4. ✅ 清理話術格式（多餘空格、換行）")
print("5. ✅ 關鍵詞去重和限制數量")

# 顯示幾個範例
print("\n優化後範例:")
sample_indices = [0, 10, 50, 100, 150]
for idx in sample_indices:
    if idx < len(outputs):
        item = outputs[idx]
        print(f"\n【範例 {idx+1}】")
        print(f"分類: {item['category']}")
        print(f"ID: {item['id']}")
        print(f"關鍵詞: {item['key_word']}")
        
        # 提取原始答案
        answer = item['reply_content']
        raw_answer = answer.replace('<code>', '').replace('</code>', '')
        
        # 顯示前80個字符
        preview = raw_answer[:80] + '...' if len(raw_answer) > 80 else raw_answer
        print(f"回應: {preview}")