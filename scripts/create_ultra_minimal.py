import json

print("創建極簡版本...")

# 讀取最小化版本
with open('yca_minimal.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"原始: {len(data)} 條，{len(json.dumps(data))/1024:.1f}KB")

# 創建極簡版本（只保留 id, key_word, reply_content）
ultra_minimal = []
for item in data:
    ultra_item = {
        'id': item['id'],
        'k': item['key_word'],  # 縮短欄位名稱
        'r': item['reply_content']  # 縮短欄位名稱
        # 移除 category（如果需要可以加回來）
    }
    ultra_minimal.append(ultra_item)

# 輸出極簡版本
output_file = 'yca_ultra_minimal.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(ultra_minimal, f, ensure_ascii=False, indent=2)

ultra_size = len(json.dumps(ultra_minimal))/1024
print(f"極簡版本: {len(ultra_minimal)} 條，{ultra_size:.1f}KB")

# 創建無縮進版本
compact_file = 'yca_ultra_compact.json'
with open(compact_file, 'w', encoding='utf-8') as f:
    json.dump(ultra_minimal, f, ensure_ascii=False, separators=(',', ':'))

compact_size = len(json.dumps(ultra_minimal, separators=(',', ':')))/1024
print(f"極簡緊湊: {len(ultra_minimal)} 條，{compact_size:.1f}KB")

# 創建 CSV 格式（如果 JSON 不行）
print("\n創建 CSV 格式...")
csv_lines = ['id,key_word,reply_content']
for item in data[:50]:  # 先創建前50條測試
    # 清理內容（移除逗號和換行）
    reply_clean = item['reply_content'].replace(',', '，').replace('\n', ' ')
    csv_lines.append(f'{item["id"]},"{item["key_word"]}","{reply_clean}"')

csv_file = 'yca_sample.csv'
with open(csv_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(csv_lines))

print(f"CSV 樣本: 50 條 -> {csv_file}")

print("\n=== 解決方案總結 ===")
print("1. 【推薦】yca_ultra_minimal.json - 極簡版本 (約 120KB)")
print("   - 只保留: id, key_word, reply_content")
print("   - 欄位名稱縮短: k=key_word, r=reply_content")
print()
print("2. yca_ultra_compact.json - 極簡緊湊版 (約 110KB)")
print("   - 同上，但無縮進，更小")
print()
print("3. yca_minimal.json - 最小化版本 (約 160KB)")
print("   - 保留: id, category, key_word, reply_content")
print()
print("4. yca_sample.csv - CSV 格式樣本 (50條)")
print("   - 如果 JSON 都不行，可以試試 CSV")
print()
print("建議先試 yca_ultra_minimal.json，檔案最小。")