import json

print("將正確格式的檔案分成兩批...")

# 讀取正確格式的檔案
with open('yca_correct_format.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"總共 {len(data)} 條話術")

# 按ID排序（從大到小）
data_sorted = sorted(data, key=lambda x: x['id'], reverse=True)

# 分成兩批
batch_size = len(data_sorted) // 2
batch1 = data_sorted[:batch_size]
batch2 = data_sorted[batch_size:]

print(f"\n分批結果:")
print(f"第一批: ID {batch1[0]['id']} 到 {batch1[-1]['id']}, {len(batch1)} 條")
print(f"第二批: ID {batch2[0]['id']} 到 {batch2[-1]['id']}, {len(batch2)} 條")

# 輸出第一批
batch1_file = 'yca_format_batch1.json'
with open(batch1_file, 'w', encoding='utf-8') as f:
    json.dump(batch1, f, ensure_ascii=False, indent=2)

batch1_size = len(json.dumps(batch1))/1024
print(f"\n第一批: {batch1_file}, {len(batch1)} 條, {batch1_size:.1f}KB")

# 輸出第二批
batch2_file = 'yca_format_batch2.json'
with open(batch2_file, 'w', encoding='utf-8') as f:
    json.dump(batch2, f, ensure_ascii=False, indent=2)

batch2_size = len(json.dumps(batch2))/1024
print(f"第二批: {batch2_file}, {len(batch2)} 條, {batch2_size:.1f}KB")

# 顯示格式範例
print("\n=== 格式驗證（與你提供的範例對比）===")
print("\n【你的範例格式】:")
print('  "id": 254,')
print('  "key_word": "關鍵字",')
print('  "is_text_match": true,')
print('  "is_display_name_match": false,')
print('  "is_sticker_pack_name_match": false,')
print('  "is_regex_model": true,')

print("\n【我生成的格式】:")
sample = batch1[0]
print(f'  "id": {sample["id"]},')
print(f'  "key_word": "{sample["key_word"]}",')
print(f'  "is_text_match": {sample["is_text_match"]},')
print(f'  "is_display_name_match": {sample["is_display_name_match"]},')
print(f'  "is_sticker_pack_name_match": {sample["is_sticker_pack_name_match"]},')
print(f'  "is_regex_model": {sample["is_regex_model"]},')

print("\n【HTML格式對比】:")
print("你的範例:")
print('  "reply_content": "<pre class=\\"ql-syntax\\" spellcheck=\\"false\\">内容</pre><p>..."')
print("\n我生成的:")
content_preview = sample["reply_content"]
if len(content_preview) > 80:
    print(f'  "reply_content": "{content_preview[:80]}..."')
else:
    print(f'  "reply_content": "{content_preview}"')

print("\n=== 匯入建議 ===")
print("1. 先匯入: yca_format_batch1.json")
print("2. 檢查是否顯示正常（不再空白）")
print("3. 再匯入: yca_format_batch2.json")
print("\n如果還有問題，請告訴我具體的錯誤訊息！")