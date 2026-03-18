import json
import re

print("根據正確格式重新生成檔案...")

# 讀取原始資料
with open('yca_input.json', 'r', encoding='utf-8') as f:
    raw_data = json.load(f)

print(f"總共 {len(raw_data)} 條話術")

# 根據你的範例創建正確格式
def create_correct_item(item_id, category, key_word, answer):
    """根據提供的範例創建正確格式的項目"""
    
    # 基礎設定（根據你的範例）
    base_item = {
        "id": item_id,
        "key_word": key_word,
        "is_text_match": True,
        "is_display_name_match": False,
        "is_sticker_pack_name_match": False,  # 預設false，某些情況為true
        "is_regex_model": True,
        "is_ignore_case": False,  # 預設false，某些情況為true
        "is_ignore_admin": False,
        "is_ignore_ordinary_members": False,
        "reply_content": "",  # 會根據內容填充
        "reply_buttons": [],
        "del_key_word_msg_time": -1,
        "del_reply_msg_time": -1,
        "is_reply_confirm": False,  # 預設false，某些情況為true
        "limit_sender_type": "nothing",
        "limit_sender_time": 0
    }
    
    # 根據內容調整設定
    if '帳號' in key_word or '編號' in key_word or '手機' in key_word:
        base_item["is_sticker_pack_name_match"] = True
        base_item["is_ignore_case"] = True
    
    # 如果有按鈕相關內容
    if '按鈕' in answer or '鏈結' in answer:
        base_item["reply_buttons"] = [[{"label": "按鈕名稱", "url": "https://按鈕鏈結.com"}]]
        base_item["is_reply_confirm"] = True
    
    # 格式化 reply_content
    # 清理內容：移除多餘空格，保留換行
    cleaned_answer = answer.strip()
    cleaned_answer = re.sub(r'\n{3,}', '\n\n', cleaned_answer)
    
    # 使用正確的HTML格式
    if '{MENTION}' in answer:
        # 特殊格式：包含變數
        base_item["reply_content"] = f'<p>{{MENTION}} ← 答覆區變數 / </p>'
    else:
        # 正常格式：使用 <pre class="ql-syntax">
        base_item["reply_content"] = f'<pre class="ql-syntax" spellcheck="false">{cleaned_answer}\n</pre><p><strong><span class="ql-cursor"> </span></strong></p>'
    
    return base_item

# 分析話術內容，推測關鍵詞
def analyze_keyword(answer):
    """分析話術內容，推測會員會問什麼"""
    answer_lower = answer.lower()
    
    # 帳號相關
    if any(word in answer_lower for word in ['账号', '帐号', '会员号', 'id']):
        return '(帳號|編號|手機) '
    
    # 存款相關
    elif '存款' in answer_lower or '充值' in answer_lower:
        if '未到' in answer_lower or '没到' in answer_lower:
            return '存款没到 充值未到'
        return '存款 充值'
    
    # 提款相關
    elif '提款' in answer_lower or '取款' in answer_lower:
        if '流水' in answer_lower:
            return '流水不够 无法取款'
        return '提款 取款'
    
    # 等待/查詢
    elif '稍等' in answer_lower or '等待' in answer_lower:
        return '处理好了吗 还要等多久'
    
    # 優惠
    elif '优惠' in answer_lower or '彩金' in answer_lower:
        return '优惠 彩金 活动'
    
    # 驗證碼
    elif '验证码' in answer_lower:
        return '验证码 收不到'
    
    # 默認
    return '關鍵字'

# 處理所有話術
output_data = []
current_id = 254

for item in raw_data:
    category = item.get('分类', '')
    title = item.get('话术标题', '')
    answer = item.get('话术答案', '')
    
    # 分析關鍵詞
    key_word = analyze_keyword(answer)
    
    # 創建正確格式的項目
    correct_item = create_correct_item(current_id, category, key_word, answer)
    
    output_data.append(correct_item)
    current_id -= 1

# 輸出正確格式的JSON
output_file = 'yca_correct_format.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print(f'\n已生成 {len(output_data)} 條記錄到 {output_file}')

# 顯示範例
print("\n=== 正確格式範例 ===")
for i in range(min(5, len(output_data))):
    item = output_data[i]
    print(f"\n【範例 {i+1}】ID: {item['id']}")
    print(f"關鍵詞: {item['key_word']}")
    print(f"is_sticker_pack_name_match: {item['is_sticker_pack_name_match']}")
    print(f"is_ignore_case: {item['is_ignore_case']}")
    print(f"is_reply_confirm: {item['is_reply_confirm']}")
    
    # 顯示部分內容
    content_preview = item['reply_content']
    if len(content_preview) > 100:
        print(f"內容: {content_preview[:100]}...")
    else:
        print(f"內容: {content_preview}")

# 也創建分批版本
print("\n=== 創建分批版本 ===")
batch_size = len(output_data) // 2
batch1 = output_data[:batch_size]
batch2 = output_data[batch_size:]

batch1_file = 'yca_correct_batch1.json'
with open(batch1_file, 'w', encoding='utf-8') as f:
    json.dump(batch1, f, ensure_ascii=False, indent=2)

batch2_file = 'yca_correct_batch2.json'
with open(batch2_file, 'w', encoding='utf-8') as f:
    json.dump(batch2, f, ensure_ascii=False, indent=2)

print(f"第一批: {batch1_file}, {len(batch1)} 條")
print(f"第二批: {batch2_file}, {len(batch2)} 條")

print("\n=== 格式說明 ===")
print("✅ 使用正確的欄位名稱（snake_case）")
print("✅ reply_content 使用正確的HTML格式")
print("✅ 根據內容自動調整設定（如 is_sticker_pack_name_match）")
print("✅ 關鍵詞分析基於話術內容")
print("\n請先試試 yca_correct_batch1.json！")