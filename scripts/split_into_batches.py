import json

print("將話術分成兩批...")

# 讀取極簡版本
with open('yca_ultra_minimal.json', 'r', encoding='utf-8') as f:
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
batch1_file = 'yca_batch_1.json'
with open(batch1_file, 'w', encoding='utf-8') as f:
    json.dump(batch1, f, ensure_ascii=False, indent=2)

batch1_size = len(json.dumps(batch1))/1024
print(f"\n第一批: {batch1_file}, {len(batch1)} 條, {batch1_size:.1f}KB")

# 輸出第二批
batch2_file = 'yca_batch_2.json'
with open(batch2_file, 'w', encoding='utf-8') as f:
    json.dump(batch2, f, ensure_ascii=False, indent=2)

batch2_size = len(json.dumps(batch2))/1024
print(f"第二批: {batch2_file}, {len(batch2)} 條, {batch2_size:.1f}KB")

# 也創建包含分類的版本（如果需要）
print("\n創建包含分類的分批版本...")
with open('yca_minimal.json', 'r', encoding='utf-8') as f:
    data_with_category = json.load(f)

data_with_category_sorted = sorted(data_with_category, key=lambda x: x['id'], reverse=True)
batch1_with_cat = data_with_category_sorted[:batch_size]
batch2_with_cat = data_with_category_sorted[batch_size:]

batch1_cat_file = 'yca_batch_1_with_category.json'
with open(batch1_cat_file, 'w', encoding='utf-8') as f:
    json.dump(batch1_with_cat, f, ensure_ascii=False, indent=2)

batch2_cat_file = 'yca_batch_2_with_category.json'
with open(batch2_cat_file, 'w', encoding='utf-8') as f:
    json.dump(batch2_with_cat, f, ensure_ascii=False, indent=2)

print(f"第一批(含分類): {batch1_cat_file}, {len(batch1_with_cat)} 條")
print(f"第二批(含分類): {batch2_cat_file}, {len(batch2_with_cat)} 條")

# 顯示每批的內容範例
print("\n=== 第一批範例 ===")
for i in range(min(3, len(batch1))):
    item = batch1[i]
    print(f"{i+1}. ID: {item['id']}")
    print(f"   關鍵詞: {item['k']}")
    reply = item['r'].replace('<code>', '').replace('</code>', '')
    if len(reply) > 60:
        print(f"   回應: {reply[:60]}...")
    else:
        print(f"   回應: {reply}")
    print()

print("=== 第二批範例 ===")
for i in range(min(3, len(batch2))):
    item = batch2[i]
    print(f"{i+1}. ID: {item['id']}")
    print(f"   關鍵詞: {item['k']}")
    reply = item['r'].replace('<code>', '').replace('</code>', '')
    if len(reply) > 60:
        print(f"   回應: {reply[:60]}...")
    else:
        print(f"   回應: {reply}")
    print()

print("\n=== 分批匯入建議 ===")
print("1. 先匯入第一批: yca_batch_1.json")
print("2. 測試是否成功")
print("3. 再匯入第二批: yca_batch_2.json")
print("\n如果還是有大小問題，可以分成更多批！")