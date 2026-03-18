import json
import re

print("重新分析關鍵詞，基於話術內容而非標題...")

# 讀取原始檔案
with open('yca_input.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"總共 {len(data)} 條話術")

# 分析話術內容，推測會員會問什麼
def analyze_answer(answer):
    """分析話術內容，推測會員會問什麼問題"""
    
    # 轉為小寫方便分析
    answer_lower = answer.lower()
    
    # 存款相關
    if any(word in answer_lower for word in ['存款', '充值', '到账', '未到']):
        if '未到' in answer_lower or '没到' in answer_lower:
            return '存款没到 充值未到 钱没到账'
        elif '查询' in answer_lower:
            return '存款查询 充值记录'
        else:
            return '存款 充值 怎么存款'
    
    # 提款相關
    elif any(word in answer_lower for word in ['提款', '取款', '出款', '流水']):
        if '失败' in answer_lower or '不成功' in answer_lower:
            return '提款失败 取款不成功 为什么不能提款'
        elif '流水' in answer_lower:
            return '流水不够 无法取款 流水问题'
        elif '审核' in answer_lower:
            return '提款审核 审核多久 为什么审核'
        else:
            return '提款 取款 怎么提款'
    
    # 等待/查詢相關
    elif any(word in answer_lower for word in ['稍等', '等待', '查询', '处理中']):
        if '财务' in answer_lower:
            return '处理好了吗 还要等多久 查询进度'
        elif '相关部门' in answer_lower:
            return '查得怎么样 有结果了吗'
        else:
            return '好了吗 多久 查询'
    
    # 帳號相關
    elif any(word in answer_lower for word in ['账号', '帐号', '会员号', 'id']):
        return '账号 会员号 ID 怎么查询'
    
    # 優惠相關
    elif any(word in answer_lower for word in ['优惠', '彩金', '活动', '礼金']):
        return '优惠 彩金 活动 有什么优惠'
    
    # 驗證碼
    elif '验证码' in answer_lower:
        return '验证码 收不到短信 验证码错误'
    
    # 登錄問題
    elif any(word in answer_lower for word in ['登录', '登陆', '无法登录']):
        return '登录不了 无法登录 打不开'
    
    # 遊戲問題
    elif '游戏' in answer_lower:
        return '游戏问题 加载不了 卡住'
    
    # 體育相關
    elif '体育' in answer_lower:
        return '体育 赛事 注单 比分'
    
    # 客服相關
    elif '客服' in answer_lower:
        return '客服 联系不上 找不到客服'
    
    # 投訴抱怨
    elif any(word in answer_lower for word in ['投诉', '抱怨', '不满意']):
        return '投诉 抱怨 不满意'
    
    # 輸錢相關
    elif any(word in answer_lower for word in ['输钱', '一直输', '运气']):
        return '输钱 一直输 运气不好'
    
    # 默認：提取話術中的關鍵詞
    else:
        # 提取中文字詞作為關鍵詞
        chinese_words = re.findall(r'[\u4e00-\u9fff]{2,}', answer)
        # 取前3個不同的詞
        unique_words = list(dict.fromkeys(chinese_words))[:3]
        return ' '.join(unique_words) if unique_words else '咨询 问题'

# 測試幾個範例
print("\n=== 關鍵詞分析範例 ===")
test_examples = [
    "好的，请您稍等一下，立即为您提交到财务中心进行查询处理。 ※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验充值提现秒到 ✅额外彩金回馈 ✅ 有效规避风控。",
    "已经为您转交至财务中心查询处理中，需要占用您一点时间，给您带来不便，还请见谅。 ※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验充值提现秒到 ✅额外彩金回馈 ✅ 有效规避风控。",
    "十分理解您焦急的心情，正抓紧跟",
    "查询到您的流水已经更新，请您刷新页面后就可以提款了，因为网站是多平台同时运行的，需要数据传输更新的过程，正常注单结算后20分钟内更新完毕（体育注单会延迟到30分钟左右），在数据未更新的情况下进行提款操作也会提示流水未达到无法取款，建议您游戏完毕后，等待一会后即可提款。",
    "为了能更好地为您提供服务，请您提供您的【会员帐号】或【ID】以便为您提交相关部门进行查询。"
]

for i, example in enumerate(test_examples, 1):
    keywords = analyze_answer(example)
    print(f"\n範例{i}:")
    print(f"話術: {example[:60]}...")
    print(f"會員會問: {keywords}")

# 重新處理所有話術
print("\n=== 重新處理所有話術 ===")

base = {
    'istextmatch': True,
    'isdisplayname_match': False,
    'isstickerpacknamematch': False,
    'isregexmodel': True,
    'isignorecase': False,
    'isignoreadmin': False,
    'isignoreordinary_members': False,
    'reply_buttons': [],
    'delkeywordmsgtime': -1,
    'delreplymsg_time': -1,
    'isreplyconfirm': False,
    'limitsendertype': 'nothing',
    'limitsendertime': 0
}

outputs = []
start_id = 254

for item in data:
    category = item.get('分类', '')
    title = item.get('话术标题', '')
    answer = item.get('话术答案', '')
    
    # 分析話術內容，推測會員會問什麼
    key_word = analyze_answer(answer)
    
    # 建立輸出項目
    item_output = base.copy()
    item_output['id'] = start_id
    item_output['category'] = category
    item_output['key_word'] = key_word
    item_output['reply_content'] = f'<code>{answer}</code>'
    
    outputs.append(item_output)
    start_id -= 1

# 輸出 JSON
output_file = 'yca_fixed_keywords.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(outputs, f, ensure_ascii=False, indent=2)

print(f'\n已生成 {len(outputs)} 條記錄到 {output_file}')
print(f'最後一個 ID: {start_id + 1}')

# 顯示修正後的範例
print("\n=== 修正後範例 ===")
# 找到「稍等」相關的話術
wait_examples = []
for i, item in enumerate(data):
    if '稍等' in item.get('话术答案', ''):
        wait_examples.append((i, item))

for idx, (i, item) in enumerate(wait_examples[:3]):
    fixed_item = outputs[i]
    print(f"\n【稍等{idx+1}】修正後:")
    print(f"原標題: {item['话术标题']}")
    print(f"分類: {fixed_item['category']}")
    print(f"ID: {fixed_item['id']}")
    print(f"會員會問: {fixed_item['key_word']}")
    answer = fixed_item['reply_content'].replace('<code>', '').replace('</code>', '')
    print(f"客服回應: {answer[:80]}...")