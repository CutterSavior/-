import json

print("創建更小的批次...")

# 讀取正確格式的檔案
with open('yca_correct_format.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"總共 {len(data)} 條話術")

# 按ID排序（從大到小）
data_sorted = sorted(data, key=lambda x: x['id'], reverse=True)

# 分成4批
batch_count = 4
batch_size = len(data_sorted) // batch_count
batches = []

for i in range(batch_count):
    start_idx = i * batch_size
    end_idx = start_idx + batch_size if i < batch_count - 1 else len(data_sorted)
    batch = data_sorted[start_idx:end_idx]
    batches.append(batch)
    
    print(f"批次{i+1}: ID {batch[0]['id']} 到 {batch[-1]['id']}, {len(batch)} 條")

# 輸出每個批次
for i, batch in enumerate(batches):
    batch_file = f'yca_batch_{i+1}_of_{batch_count}.json'
    with open(batch_file, 'w', encoding='utf-8') as f:
        json.dump(batch, f, ensure_ascii=False, indent=2)
    
    batch_size_kb = len(json.dumps(batch))/1024
    print(f"   -> {batch_file}, {batch_size_kb:.1f}KB")

# 創建更緊湊的版本（無縮進）
print("\n創建無縮進的緊湊版本...")
for i, batch in enumerate(batches):
    compact_file = f'yca_compact_batch_{i+1}.json'
    with open(compact_file, 'w', encoding='utf-8') as f:
        json.dump(batch, f, ensure_ascii=False, separators=(',', ':'))
    
    compact_size = len(json.dumps(batch, separators=(',', ':')))/1024
    print(f"批次{i+1}: {compact_file}, {compact_size:.1f}KB")

# 創建極小批次（每批50條）
print("\n創建極小批次（每批50條）...")
tiny_batch_size = 50
tiny_batches = []
for i in range(0, len(data_sorted), tiny_batch_size):
    tiny_batch = data_sorted[i:i + tiny_batch_size]
    tiny_batches.append(tiny_batch)

for i, batch in enumerate(tiny_batches):
    tiny_file = f'yca_tiny_batch_{i+1}.json'
    with open(tiny_file, 'w', encoding='utf-8') as f:
        json.dump(batch, f, ensure_ascii=False, indent=2)
    
    tiny_size = len(json.dumps(batch))/1024
    print(f"批次{i+1}: {tiny_file}, ID {batch[0]['id']}-{batch[-1]['id']}, {len(batch)}條, {tiny_size:.1f}KB")

# 創建測試批次（只包含前10條）
print("\n創建測試批次（前10條）...")
test_batch = data_sorted[:10]
test_file = 'yca_test_10.json'
with open(test_file, 'w', encoding='utf-8') as f:
    json.dump(test_batch, f, ensure_ascii=False, indent=2)

test_size = len(json.dumps(test_batch))/1024
print(f"測試批次: {test_file}, 10條, {test_size:.1f}KB")

# 顯示測試批次內容
print("\n=== 測試批次內容 ===")
for i, item in enumerate(test_batch):
    print(f"\n{i+1}. ID: {item['id']}")
    print(f"   關鍵詞: {item['key_word']}")
    
    # 簡化顯示
    content = item['reply_content']
    if len(content) > 60:
        # 移除HTML標籤顯示純文字
        import re
        text_only = re.sub(r'<[^>]+>', '', content)
        print(f"   內容: {text_only[:60]}...")
    else:
        print(f"   內容: {content}")

print("\n=== 建議匯入順序 ===")
print("1. 先試: yca_test_10.json (最小，測試用)")
print("2. 如果成功，試: yca_tiny_batch_1.json (50條)")
print("3. 逐步增加批次大小")
print("\n如果10條都太大，可能需要調整格式或壓縮內容。")