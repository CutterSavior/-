import json

print("創建最小化版本...")

# 讀取修正後的檔案
with open('yca_proper_keywords.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"原始資料: {len(data)} 條，{len(json.dumps(data))/1024:.1f}KB")

# 創建最小化版本（只保留必要欄位）
minimal_data = []
for item in data:
    minimal_item = {
        'id': item['id'],
        'category': item['category'],
        'key_word': item['key_word'],
        'reply_content': item['reply_content']
        # 移除所有其他設定欄位（使用系統預設值）
    }
    minimal_data.append(minimal_item)

# 輸出最小化版本
output_file = 'yca_minimal.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(minimal_data, f, ensure_ascii=False, indent=2)

minimal_size = len(json.dumps(minimal_data))/1024
print(f"最小化版本: {len(minimal_data)} 條，{minimal_size:.1f}KB")
print(f"檔案大小減少: {(1 - minimal_size/(len(json.dumps(data))/1024))*100:.1f}%")

# 創建更緊湊的版本（無縮進）
compact_file = 'yca_compact.json'
with open(compact_file, 'w', encoding='utf-8') as f:
    json.dump(minimal_data, f, ensure_ascii=False, separators=(',', ':'))

compact_size = len(json.dumps(minimal_data, separators=(',', ':')))/1024
print(f"緊湊版本: {len(minimal_data)} 條，{compact_size:.1f}KB")

# 創建分割版本（按分類）
print("\n創建按分類分割的版本...")
categorized = {}
for item in minimal_data:
    category = item['category']
    if category not in categorized:
        categorized[category] = []
    categorized[category].append(item)

# 輸出每個分類的檔案
for category, items in categorized.items():
    # 清理分類名稱（用於檔案名）
    safe_name = category.replace('/', '_').replace('\\', '_').replace(':', '_')
    cat_file = f'yca_category_{safe_name}.json'
    
    with open(cat_file, 'w', encoding='utf-8') as f:
        json.dump(items, f, ensure_ascii=False, indent=2)
    
    print(f"  {category}: {len(items)} 條 -> {cat_file}")

print("\n=== 可用檔案 ===")
print("1. yca_minimal.json - 最小化版本（保留必要欄位）")
print("2. yca_compact.json - 緊湊格式（無縮進）")
print("3. yca_category_*.json - 按分類分割的檔案")
print("\n建議先試試 yca_minimal.json，檔案最小。")