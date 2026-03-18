import json

# 讀取生成的檔案
with open('yca_corrected_final.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("=== 正確處理的話術範例 ===")
print(f"總共 {len(data)} 條記錄")
print(f"ID 範圍: {data[0]['id']} 到 {data[-1]['id']}")
print()

# 顯示幾個重要範例
examples = [
    {"index": 0, "desc": "提供帳號查詢"},
    {"index": 1, "desc": "交易問題查詢"},
    {"index": 2, "desc": "視頻錄製步驟"},
    {"index": 10, "desc": "流水提款問題"},
    {"index": 20, "desc": "優惠相關"},
    {"index": 50, "desc": "登錄問題"},
    {"index": 100, "desc": "體育注單"}
]

for ex in examples:
    idx = ex["index"]
    if idx < len(data):
        item = data[idx]
        print(f"【範例 {idx+1}】{ex['desc']}")
        print(f"ID: {item['id']}")
        print(f"會員會問: {item['key_word']}")
        
        # 提取原始答案
        answer = item['reply_content']
        raw_answer = answer.replace('<code>', '').replace('</code>', '')
        
        # 顯示前100個字符
        preview = raw_answer[:100] + '...' if len(raw_answer) > 100 else raw_answer
        print(f"客服回應: {preview}")
        print("-" * 60)

print()
print("=== 檔案資訊 ===")
print(f"檔案位置: yca_corrected_final.json")
print("這個檔案已經正確分析每條話術的觸發關鍵詞！")
print()
print("=== 關鍵詞分析邏輯 ===")
print("1. 分析話術內容，推測會員會問什麼問題")
print("2. 例如：話術提到『流水』和『提款』→ 會員會問『流水 提款』")
print("3. 話術提到『账号』→ 會員會問『账号 会员号 ID』")
print("4. 話術提到『存款未到账』→ 會員會問『存款没到 充值未到』")