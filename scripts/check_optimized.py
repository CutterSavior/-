import json

# 讀取優化後的檔案
with open('yca_optimized_with_category.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=== 優化後的話術表 ===")
print(f"總記錄數: {len(data)}")
print(f"ID範圍: {data[0]['id']} 到 {data[-1]['id']}")
print()

# 顯示分類統計
categories = {}
for item in data:
    cat = item['category']
    categories[cat] = categories.get(cat, 0) + 1

print("分類統計:")
for cat, count in sorted(categories.items(), key=lambda x: x[1], reverse=True):
    print(f"  {cat}: {count}條")
print()

# 顯示優化範例
print("=== 優化範例 ===")
examples = [
    {"index": 0, "note": "基本查詢"},
    {"index": 10, "note": "流水提款"},
    {"index": 50, "note": "優惠相關"},
    {"index": 100, "note": "遊戲問題"}
]

for ex in examples:
    idx = ex["index"]
    if idx < len(data):
        item = data[idx]
        print(f"\n【範例 {idx+1}】{ex['note']}")
        print(f"分類: {item['category']}")
        print(f"ID: {item['id']}")
        print(f"關鍵詞: {item['key_word']}")
        
        # 提取原始答案
        answer = item['reply_content']
        raw_answer = answer.replace('<code>', '').replace('</code>', '')
        
        # 顯示前100個字符
        if len(raw_answer) > 100:
            print(f"回應: {raw_answer[:100]}...")
        else:
            print(f"回應: {raw_answer}")
        print("-" * 60)

print()
print("=== 優化功能總結 ===")
print("1. 添加了分類欄位 (category) - 便於分類管理")
print("2. 使用正則表達式分析話術內容 - 更準確的關鍵詞提取")
print("3. 根據分類預設關鍵詞 - 提高匹配準確率")
print("4. 清理話術格式 - 移除多餘空格和換行")
print("5. 關鍵詞去重和限制數量 - 最多5個關鍵詞")
print()
print("=== 檔案資訊 ===")
print("檔案: yca_optimized_with_category.json")
print("位置: 當前工作目錄")
print("可直接匯入使用！")