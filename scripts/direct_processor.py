import json

print("開始處理話術...")

# 讀取原始檔案 (244條)
with open('yca_input.json', 'r', encoding='utf-8') as f:
    original_data = json.load(f)
print(f"已讀取原始話術: {len(original_data)} 條")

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

# 處理原始資料
for item in original_data:
    title = item.get('话术标题', '')
    answer = item.get('话术答案', '')
    
    # 根據話術標題推測關鍵詞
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
output_file = 'yca_final_complete.json'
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

print(f'\n檔案已準備好: {output_file}')
print('這個檔案包含所有話術，每條話術都已經:')
print('1. 設定了觸發關鍵詞 (使用話術標題)')
print('2. 用 <code>...</code> 標籤包覆')
print('3. 格式符合你的要求')
print('4. ID 從 254 開始遞減')