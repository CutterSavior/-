import json

# 讀取原始檔案
with open('yca_input.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"總共 {len(data)} 條話術")

# 基礎模板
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

# 簡單的關鍵詞分析函數
def get_keywords(answer):
    answer_lower = answer.lower()
    
    # 存款相關
    if '存款' in answer_lower or '充值' in answer_lower:
        if '未到' in answer_lower or '没到' in answer_lower:
            return '存款没到 充值未到 钱没到账'
        return '存款 充值 怎么存款'
    
    # 提款相關
    elif '提款' in answer_lower or '取款' in answer_lower:
        if '流水' in answer_lower:
            return '流水不够 无法取款 流水问题'
        return '提款 取款 怎么提款'
    
    # 等待/查詢
    elif '稍等' in answer_lower or '等待' in answer_lower:
        return '处理好了吗 还要等多久 查询进度'
    
    # 帳號
    elif '账号' in answer_lower or '帐号' in answer_lower:
        return '账号 会员号 ID'
    
    # 優惠
    elif '优惠' in answer_lower or '彩金' in answer_lower:
        return '优惠 彩金 活动'
    
    # 驗證碼
    elif '验证码' in answer_lower:
        return '验证码 收不到短信'
    
    # 登錄
    elif '登录' in answer_lower:
        return '登录不了 无法登录'
    
    # 遊戲
    elif '游戏' in answer_lower:
        return '游戏问题 加载不了'
    
    # 體育
    elif '体育' in answer_lower:
        return '体育 赛事 注单'
    
    # 默認
    return '咨询 问题 帮忙'

# 處理所有話術
for item in data:
    category = item.get('分类', '')
    title = item.get('话术标题', '')
    answer = item.get('话术答案', '')
    
    # 使用話術內容分析關鍵詞
    key_word = get_keywords(answer)
    
    # 建立輸出
    item_output = base.copy()
    item_output['id'] = start_id
    item_output['category'] = category
    item_output['key_word'] = key_word
    item_output['reply_content'] = f'<code>{answer}</code>'
    
    outputs.append(item_output)
    start_id -= 1

# 輸出
output_file = 'yca_proper_keywords.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(outputs, f, ensure_ascii=False, indent=2)

print(f'已生成 {len(outputs)} 條記錄到 {output_file}')

# 顯示修正範例
print("\n=== 關鍵詞修正範例 ===")

# 找到「稍等」的話術
for i, item in enumerate(data):
    if '稍等' in item.get('话术答案', ''):
        fixed = outputs[i]
        print(f"\n【話術{i+1}】")
        print(f"原標題: {item['话术标题']}")
        print(f"修正後關鍵詞: {fixed['key_word']}")
        
        # 顯示部分內容
        answer = fixed['reply_content'].replace('<code>', '').replace('</code>', '')
        if len(answer) > 80:
            print(f"內容: {answer[:80]}...")
        else:
            print(f"內容: {answer}")
        print("-" * 50)

print("\n=== 其他範例 ===")
# 流水提款範例
for i, item in enumerate(data):
    if '流水' in item.get('话术答案', '') and '提款' in item.get('话术答案', ''):
        fixed = outputs[i]
        print(f"\n【流水提款範例】")
        print(f"原標題: {item['话术标题']}")
        print(f"修正後關鍵詞: {fixed['key_word']}")
        break