import json

print("開始處理所有話術...")

# 讀取原始檔案 (244條)
with open('yca_input.json', 'r', encoding='utf-8') as f:
    original_data = json.load(f)
print(f"已讀取原始話術: {len(original_data)} 條")

# 讀取用戶提供的資料
with open('user_provided_data.json', 'r', encoding='utf-8') as f:
    user_data = json.load(f)
print(f"已讀取用戶提供話術: {len(user_data)} 條")

# 合併所有資料
all_data = original_data + user_data
print(f"總共話術: {len(all_data)} 條")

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

# 分析每條話術，推測會員會說什麼話來觸發
for item in all_data:
    title = item.get('话术标题', '')
    answer = item.get('话术答案', '')
    
    # 根據話術標題推測關鍵詞
    # 簡單的關鍵詞推測邏輯
    if '月免费礼金' in title:
        key_word = '月免费礼金'
    elif '生日' in title:
        key_word = '生日礼金'
    elif '大转盘' in title:
        key_word = '大转盘'
    elif '马甲包' in title:
        key_word = '马甲包'
    elif '公积金' in title:
        key_word = '公积金'
    elif '电子' in title or 'PG' in title or 'CQ9' in title or 'JDB' in title:
        key_word = '电子游戏'
    elif '优惠' in title:
        key_word = '优惠'
    elif '回归' in title:
        key_word = '回归会员'
    elif '网站' in title or '功能' in title:
        key_word = '网站功能'
    elif '体育' in title:
        key_word = '体育'
    elif '帐号' in title or '密码' in title:
        key_word = '账号密码'
    elif '验证码' in title:
        key_word = '验证码'
    elif '客诉' in title or '抱怨' in title:
        key_word = '客诉'
    elif '神秘彩金' in title:
        key_word = '神秘彩金'
    elif '返水' in title:
        key_word = '返水'
    elif '救援金' in title:
        key_word = '救援金'
    elif '红包' in title:
        key_word = '红包雨'
    elif '签到' in title:
        key_word = '签到'
    elif '特邀' in title:
        key_word = '特邀'
    elif '彩精灵' in title:
        key_word = '彩精灵'
    elif '登录' in title or '无法登录' in title:
        key_word = '无法登录'
    elif '防机器人' in title:
        key_word = '防机器人'
    elif '二次验证' in title:
        key_word = '二次验证'
    elif '客户端' in title:
        key_word = '客户端'
    elif '清除缓存' in title:
        key_word = '清除缓存'
    elif '游戏' in title:
        key_word = '游戏问题'
    elif '跳转' in title or '劫持' in title:
        key_word = '跳转网站'
    else:
        # 使用話術標題作為關鍵詞
        key_word = title
    
    # 建立輸出項目
    item_output = base.copy()
    item_output['id'] = start_id
    item_output['key_word'] = key_word
    item_output['reply_content'] = f'<code>{answer}</code>'
    
    outputs.append(item_output)
    start_id -= 1

# 輸出 JSON
output_file = 'yca_final_output.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(outputs, f, ensure_ascii=False, indent=2)

print(f'已生成 {len(outputs)} 條記錄到 {output_file}')
print(f'最後一個 ID: {start_id + 1}')

# 顯示幾個範例
print('\n範例記錄:')
for i, item in enumerate(outputs[:5]):
    print(f'{i+1}. ID: {item["id"]}')
    print(f'   關鍵詞: {item["key_word"]} (會員會說的話)')
    reply = item["reply_content"]
    preview = reply[:100] + '...' if len(reply) > 100 else reply
    print(f'   回應: {preview}')
    print()

# 顯示最後幾個範例
print('\n最後幾個範例:')
for i, item in enumerate(outputs[-5:]):
    print(f'{i+1}. ID: {item["id"]}')
    print(f'   關鍵詞: {item["key_word"]} (會員會說的話)')
    reply = item["reply_content"]
    preview = reply[:100] + '...' if len(reply) > 100 else reply
    print(f'   回應: {preview}')
    print()