import json
import re

print("創建極度壓縮版本...")

# 讀取正確格式的檔案
with open('yca_correct_format.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"原始: {len(data)} 條，{len(json.dumps(data))/1024:.1f}KB")

# 創建極度壓縮版本
def compress_item(item):
    """極度壓縮單個項目"""
    # 移除所有HTML標籤中的多餘屬性
    content = item['reply_content']
    
    # 簡化HTML：移除不必要的屬性和標籤
    # 1. 移除 <p><strong><span class="ql-cursor"> </span></strong></p>
    content = re.sub(r'<p><strong><span class="ql-cursor"> </span></strong></p>$', '', content)
    
    # 2. 簡化 <pre> 標籤
    content = re.sub(r'<pre class="ql-syntax" spellcheck="false">', '<pre>', content)
    
    # 3. 移除結尾的 \n
    content = content.rstrip('\n')
    
    return {
        'i': item['id'],  # id
        'k': item['key_word'],  # key_word
        't': item['is_text_match'],  # is_text_match
        's': item['is_sticker_pack_name_match'],  # is_sticker_pack_name_match
        'r': item['is_regex_model'],  # is_regex_model
        'c': item['is_ignore_case'],  # is_ignore_case
        'd': item['is_display_name_match'],  # is_display_name_match
        'a': item['is_ignore_admin'],  # is_ignore_admin
        'o': item['is_ignore_ordinary_members'],  # is_ignore_ordinary_members
        'rc': content,  # reply_content (壓縮後)
        'rb': item['reply_buttons'],  # reply_buttons
        'dk': item['del_key_word_msg_time'],  # del_key_word_msg_time
        'dr': item['del_reply_msg_time'],  # del_reply_msg_time
        'ir': item['is_reply_confirm'],  # is_reply_confirm
        'lt': item['limit_sender_type'],  # limit_sender_type
        'ls': item['limit_sender_time']  # limit_sender_time
    }

# 壓縮所有項目
compressed_data = [compress_item(item) for item in data]

# 輸出壓縮版本
compressed_file = 'yca_ultra_compressed.json'
with open(compressed_file, 'w', encoding='utf-8') as f:
    json.dump(compressed_data, f, ensure_ascii=False, separators=(',', ':'))

compressed_size = len(json.dumps(compressed_data, separators=(',', ':')))/1024
print(f"壓縮後: {len(compressed_data)} 條，{compressed_size:.1f}KB")
print(f"壓縮率: {(1 - compressed_size/(len(json.dumps(data))/1024))*100:.1f}%")

# 創建對照表（用於解壓縮）
field_map = {
    'i': 'id',
    'k': 'key_word',
    't': 'is_text_match',
    's': 'is_sticker_pack_name_match',
    'r': 'is_regex_model',
    'c': 'is_ignore_case',
    'd': 'is_display_name_match',
    'a': 'is_ignore_admin',
    'o': 'is_ignore_ordinary_members',
    'rc': 'reply_content',
    'rb': 'reply_buttons',
    'dk': 'del_key_word_msg_time',
    'dr': 'del_reply_msg_time',
    'ir': 'is_reply_confirm',
    'lt': 'limit_sender_type',
    'ls': 'limit_sender_time'
}

# 儲存對照表
map_file = 'yca_field_map.json'
with open(map_file, 'w', encoding='utf-8') as f:
    json.dump(field_map, f, ensure_ascii=False, indent=2)

print(f"欄位對照表: {map_file}")

# 創建極小測試批次（5條）
print("\n創建極小測試批次（5條）...")
test_5 = compressed_data[:5]
test_5_file = 'yca_test_5_compressed.json'
with open(test_5_file, 'w', encoding='utf-8') as f:
    json.dump(test_5, f, ensure_ascii=False, separators=(',', ':'))

test_5_size = len(json.dumps(test_5, separators=(',', ':')))/1024
print(f"測試5條: {test_5_file}, {test_5_size:.1f}KB")

# 顯示壓縮前後的對比
print("\n=== 壓縮前後對比 ===")
original_sample = data[0]
compressed_sample = compressed_data[0]

print("\n【壓縮前】:")
print(f"  欄位數: {len(original_sample)}")
print(f"  key_word: {original_sample['key_word']}")
print(f"  reply_content 長度: {len(original_sample['reply_content'])}")

print("\n【壓縮後】:")
print(f"  欄位數: {len(compressed_sample)} (使用單字母)")
print(f"  k: {compressed_sample['k']}")
print(f"  rc 長度: {len(compressed_sample['rc'])}")
print(f"  HTML簡化: {'<pre>' in compressed_sample['rc']}")

print("\n=== 建議測試順序 ===")
print("1. yca_test_5_compressed.json (5條，最小)")
print("2. yca_test_10.json (10條，正常格式)")
print("3. yca_tiny_batch_1.json (50條，正常格式)")
print("4. yca_compact_batch_1.json (61條，無縮進)")
print("\n如果5條都太大，可能需要：")
print("- 進一步壓縮HTML")
print("- 移除更多欄位")
print("- 使用更簡單的格式")