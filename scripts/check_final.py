import json

# 讀取生成的檔案
with open('yca_final_complete.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"總共 {len(data)} 條記錄")
print(f"ID 範圍: {data[0]['id']} 到 {data[-1]['id']}")

print("\n前5條記錄:")
for i in range(5):
    item = data[i]
    print(f"{i+1}. ID: {item['id']}")
    print(f"   關鍵詞: {item['key_word']}")
    reply = item['reply_content']
    preview = reply[:80] + '...' if len(reply) > 80 else reply
    print(f"   回應: {preview}")
    print()

print("\n最後5條記錄:")
for i in range(-5, 0):
    item = data[i]
    print(f"{abs(i)}. ID: {item['id']}")
    print(f"   關鍵詞: {item['key_word']}")
    reply = item['reply_content']
    preview = reply[:80] + '...' if len(reply) > 80 else reply
    print(f"   回應: {preview}")
    print()

print(f"\n檔案位置: C:\\Users\\Administrator\\.openclaw\\agents\\lark_bot\\workspace\\yca_final_complete.json")
print("這個檔案已經可以直接匯入使用！")