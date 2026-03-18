import json

print("創建按分類分組的話術表...")

# 讀取優化後的檔案
with open('yca_optimized_with_category.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"總共 {len(data)} 條話術")

# 按分類分組
categorized_data = {}

for item in data:
    category = item['category']
    
    # 移除分類欄位，因為現在用分組結構
    item_without_category = {k: v for k, v in item.items() if k != 'category'}
    
    if category not in categorized_data:
        categorized_data[category] = []
    
    categorized_data[category].append(item_without_category)

# 創建分組結構的輸出
output_structure = {
    "metadata": {
        "total_categories": len(categorized_data),
        "total_items": len(data),
        "generated_at": "2026-03-18 13:41",
        "version": "1.0"
    },
    "categories": categorized_data
}

# 輸出 JSON
output_file = 'yca_categorized_structure.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(output_structure, f, ensure_ascii=False, indent=2)

print(f'已生成分組結構到 {output_file}')

# 顯示分類統計
print("\n分類結構統計:")
for category, items in categorized_data.items():
    print(f"  {category}: {len(items)} 條話術")

# 創建另一種格式：單一陣列但包含分類索引
print("\n\n創建另一種格式：帶分類索引的單一陣列...")

# 為每個分類創建索引
category_index = {}
for idx, (category, items) in enumerate(categorized_data.items()):
    category_index[category] = {
        "id": idx + 1,
        "name": category,
        "count": len(items),
        "start_id": items[0]['id'] if items else 0,
        "end_id": items[-1]['id'] if items else 0
    }

# 創建帶分類索引的單一陣列
indexed_output = {
    "categories": category_index,
    "items": data  # 使用原始數據（包含category欄位）
}

output_file2 = 'yca_with_category_index.json'
with open(output_file2, 'w', encoding='utf-8') as f:
    json.dump(indexed_output, f, ensure_ascii=False, indent=2)

print(f'已生成帶分類索引的檔案到 {output_file2}')

print("\n=== 兩種格式說明 ===")
print("1. yca_categorized_structure.json")
print("   - 按分類分組的結構")
print("   - 每個分類是一個陣列")
print("   - 便於按分類瀏覽")
print()
print("2. yca_with_category_index.json")
print("   - 單一陣列，每條記錄包含category欄位")
print("   - 額外的categories索引物件")
print("   - 便於搜尋和過濾")
print()
print("請告訴我哪種格式更符合你的需求！")