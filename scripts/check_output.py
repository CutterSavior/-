import json

with open('yca_output.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('總記錄數:', len(data))
print('\n前5條記錄範例:')
for i, item in enumerate(data[:5]):
    print(f'{i+1}. ID: {item["id"]}')
    print(f'   關鍵詞: {item["key_word"]}')
    reply = item["reply_content"]
    print(f'   回應前80字: {reply[:80]}...')
    print()

print('\n隨機抽樣5條記錄:')
import random
for i in range(5):
    idx = random.randint(0, len(data)-1)
    item = data[idx]
    print(f'{i+1}. ID: {item["id"]}')
    print(f'   關鍵詞: {item["key_word"]}')
    reply = item["reply_content"]
    # 顯示前100字
    preview = reply[:100] + '...' if len(reply) > 100 else reply
    print(f'   回應: {preview}')
    print()