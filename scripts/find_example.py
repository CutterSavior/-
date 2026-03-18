import json

with open('yca_output_corrected.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('尋找「P图警告」相關記錄:')
for item in data:
    if '人工加工' in item['reply_content'] or 'P图' in item.get('key_word', ''):
        print(f'ID: {item["id"]}')
        print(f'關鍵詞: {item["key_word"]}')
        print(f'回應: {item["reply_content"][:150]}...')
        print()

print('\n尋找「存款截图」相關記錄:')
for item in data:
    if '存款截图' in item.get('key_word', ''):
        print(f'ID: {item["id"]}')
        print(f'關鍵詞: {item["key_word"]}')
        print(f'回應: {item["reply_content"][:150]}...')
        print()

print('\n隨機顯示5條記錄驗證關鍵詞分析:')
import random
for i in range(5):
    idx = random.randint(0, len(data)-1)
    item = data[idx]
    print(f'{i+1}. ID: {item["id"]}')
    print(f'   關鍵詞: {item["key_word"]} (會員會說的話)')
    reply = item["reply_content"]
    preview = reply[:100] + '...' if len(reply) > 100 else reply
    print(f'   客服回應: {preview}')
    print()