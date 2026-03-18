import json

print("創建『訊息包含』模式的話術表...")

# 定義多階段提款安慰回應
withdrawal_comfort_responses = {
    "第一階段": [
        "一般取款时间财务中心处理是3-15分钟，财务中心正在依序处理中，建议您目前可以先行稍作休息，耐心等待一下。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "您的心情客服理解，也会一直为您跟进您的款项，目前网站财务中心确实正在依序处理您的款项，您也是网站游戏一段时间的会员了，还请您把心交给我们、信任我们，财务中心一定会尽速为您出款的，还请您安心。",
        "您好，因为网站游戏火红爆奖，出款人数较多，财务中心目前正在依序处理，还请您耐心等待一下。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
        "由于提现订单较多，导致提现订单堆积，财务中心正在依序处理中，请您再耐心等候一下。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
        "由于提款人较多，财务中心汇出也需要一点时间，已经为您催促了，请您稍晚查询一下您的提款银行卡，谢谢。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
        "您好，您于稍早进线时客服有服务到您，对您是有印象的，目前也是一直有帮您跟进的，还请哥哥您先耐心等待一下，感谢您。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
        "查询到您的提款正在处理中，由于取款是系统自动审核，需要一定的时间，还请您耐心等待一会。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
        "由于提款人较多，财务中心正在火速处理当中， 耽误您的宝贵时间给您带来不便还请您多加谅解。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "您也是网站游戏一段时间的会员了，目前财务中心需要多一点时间进行处理，还请您耐心等候一下。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "您也是网站游戏一段时间的会员了，我们网站确实很少出现超过1小时多尚未完成出款的情况，目前确实取款人数较多财务中心需要多一点时间进行处理，还请您耐心等候一下。"
    ],
    "第二階段": [
        "还请您千万不要紧张，网站一直都是很有信誉，还请您相信我们，财务中心每一次出款方式都不同，还请您先行耐心等待一下。※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "请您先行稍作休息一下，稍后再查询您的银行卡，若后续一样尚未收到款项，还请您马上联系我们在线客服，我们一定会立即为您提交财务中心查询。※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "财务已经为您出款成功了，还请您注意查收呢，祝您游戏愉快，盈利多多。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "让您久等了，您的款項已为您处理完毕，请您刷新账户查看。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "让您久等了，为您查询您的取款已经成功了，请您留意您的银行卡额度。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "经核实查询您的此笔取款是已经为您处理了。如查询未收到款项，是银行方延迟到账，请您不必担心、耐心等待，到账了是会接收到通知的。※若【1小时】未到账，请联系客服将为您提交相关部门处理。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "财务已经为您处理完毕了，请您注意核对金额查收，祝您游戏愉快，盈利多多。※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "您的这笔提款相关部门正在核实中，因为网站已经批准代表是为您出款过，但是网上交易都通过银行来处理的，如果在转账期间遇到银行结算，网络延迟都有可能导致您的提款无法成功到账，需要详细查询后才能知道您的提款是否成功或者失败，如果您的这笔提款失败并且金额已经退回到网站的出款账户，相关部门会为您重新出款的，还请您稍等一会。※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "经查询您该笔款项正在处理中，由于夜间银行卡出款缓慢，还请您耐心等待到账。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "客服会一直持续帮您追踪您的取款，也感谢由于有您这样这样的高质量玩家提供的宝贵意见以及支持爱护，才使得够让我们更加成长，让网站稳坐成为第一线的娱乐网站。",
        "查询到您的提款正在处理中，由于取款是系统自动审核，需要一定的时间，因为现在热门赛事较多，提款会员人数增加一些，相关部门会多需要一些时间处理，但是也会为您成功出款的，还请您耐心等待一会，给您带来不便还请您多加谅解。",
        "查询到您的提款正在处理中，由于取款是系统自动审核，需要一定的时间，正常情况下30分钟内即可到账，现在提款人数较多，会多需要一些时间处理，但是也会为您成功出款的，还请您耐心等待一会，给您带来不便还请您见谅。",
        "刚才有帮您查询到您的取款已处理中，目前取款人数较多，财务中心需要依序处理，请您稍后刷新您的银行卡查看即可。※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
        "经财务部门反馈目前提款通道进行临时修复，修复完毕财务中心会依序处理订单 ，如有给您带来不便，还请多多谅解，谢谢。"
    ]
}

# 創建基礎模板（訊息包含模式）
def create_contain_item(item_id, key_word, responses, stage="通用"):
    """創建訊息包含模式的項目"""
    
    # 將多個回應用 <code> 分段包裝
    formatted_responses = []
    for i, response in enumerate(responses, 1):
        formatted_responses.append(f"<code>{response}</code>")
    
    # 合併所有分段
    reply_content = "\n\n".join(formatted_responses)
    
    return {
        "id": item_id,
        "key_word": key_word,
        "is_text_match": True,  # 文字匹配
        "is_display_name_match": False,
        "is_sticker_pack_name_match": False,
        "is_regex_model": False,  # 重要：不使用正則，使用包含匹配
        "is_ignore_case": True,  # 忽略大小寫
        "is_ignore_admin": False,
        "is_ignore_ordinary_members": False,
        "reply_content": reply_content,
        "reply_buttons": [],
        "del_key_word_msg_time": -1,
        "del_reply_msg_time": -1,
        "is_reply_confirm": False,
        "limit_sender_type": "nothing",
        "limit_sender_time": 0,
        "stage": stage,  # 添加階段標記
        "match_mode": "contain"  # 匹配模式標記
    }

# 創建主要話術項目
output_data = []
current_id = 300  # 從300開始，避免與現有ID衝突

# 1. 提款抱怨相關（多階段）
print("創建提款抱怨相關話術...")

# 第一階段安慰
stage1_item = create_contain_item(
    current_id,
    "提现怎么久 提现慢 提款慢 不敢再玩 太久 怎么这么久",
    withdrawal_comfort_responses["第一階段"],
    "第一階段"
)
output_data.append(stage1_item)
current_id -= 1

# 第二階段安慰
stage2_item = create_contain_item(
    current_id,
    "还没到账 还没收到 什么时候到 急死了",
    withdrawal_comfort_responses["第二階段"],
    "第二階段"
)
output_data.append(stage2_item)
current_id -= 1

# 2. 其他常見抱怨類型
common_complaints = {
    "存款問題": {
        "keywords": "存款没到 充值未到 钱没到账 存款慢",
        "responses": [
            "正在为您查询此笔存款问题，请稍候。财务中心处理存款一般为即时到账，若遇到系统维护或银行延迟，可能需要3-5分钟。",
            "查询到您的存款正在处理中，由于是系统自动审核，需要一定的时间，还请您耐心等待一会。",
            "您好，您的存款订单已提交成功，财务中心正在依序处理中，请您稍后刷新账户查看即可。"
        ]
    },
    "流水問題": {
        "keywords": "流水不够 无法取款 流水问题 为什么不能提",
        "responses": [
            "查询到您的流水已经更新，请您刷新页面后就可以提款了，因为网站是多平台同时运行的，需要数据传输更新的过程，正常注单结算后20分钟内更新完毕。",
            "您的游戏流水尚未达到提款要求，建议您继续游戏达到流水要求后再进行提款操作。",
            "流水更新需要一定时间，建议您等待20-30分钟后再尝试提款。"
        ]
    },
    "帳號問題": {
        "keywords": "账号 会员号 ID 忘记密码 无法登录",
        "responses": [
            "为了能更好地为您提供服务，请您提供您的【会员帐号】或【ID】以便为您提交相关部门进行查询。",
            "若您忘记密码，请提供您的会员账号，我们将为您重置密码。",
            "查询到您的账号状态正常，若无法登录可能是网络问题，建议您清除缓存后重试。"
        ]
    },
    "優惠問題": {
        "keywords": "优惠 彩金 活动 礼金 怎么领取",
        "responses": [
            "网站目前有众多优惠活动，详情请查看活动页面或咨询在线客服。",
            "您的彩金申请已提交，财务中心审核通过后会为您添加。",
            "生日礼金需要您提供身份证明，审核通过后即可领取。"
        ]
    }
}

print("創建其他常見抱怨話術...")
for category, data in common_complaints.items():
    item = create_contain_item(
        current_id,
        data["keywords"],
        data["responses"],
        category
    )
    output_data.append(item)
    current_id -= 1

# 3. 從原始資料中提取更多話術（轉換為包含模式）
print("轉換原始話術為包含模式...")
try:
    with open('yca_input.json', 'r', encoding='utf-8') as f:
        raw_data = json.load(f)
    
    # 取前20條轉換為示例
    for i, item in enumerate(raw_data[:20]):
        answer = item.get('话术答案', '')
        title = item.get('话术标题', '')
        
        # 根據內容提取關鍵詞
        if '存款' in answer:
            keywords = "存款 充值 怎么存款"
        elif '提款' in answer:
            keywords = "提款 取款 怎么提款"
        elif '账号' in answer:
            keywords = "账号 会员号 ID"
        elif '稍等' in answer:
            keywords = "稍等 等待 查询"
        else:
            keywords = "咨询 问题 帮忙"
        
        new_item = create_contain_item(
            current_id,
            keywords,
            [answer],  # 單一回應
            "常用語"
        )
        output_data.append(new_item)
        current_id -= 1
        
except Exception as e:
    print(f"讀取原始資料失敗: {e}")

# 輸出JSON
output_file = 'yca_contain_mode.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print(f'\n已生成 {len(output_data)} 條記錄到 {output_file}')

# 顯示範例
print("\n=== 『訊息包含』模式範例 ===")
print("\n【提款抱怨 - 第一階段】")
sample = output_data[0]
print(f"ID: {sample['id']}")
print(f"關鍵詞: {sample['key_word']}")
print(f"匹配模式: {sample['match_mode']}")
print(f"階段: {sample['stage']}")
print(f"is_regex_model: {sample['is_regex_model']} (重要：False表示使用包含匹配)")
print(f"is_ignore_case: {sample['is_ignore_case']} (重要：True表示忽略大小寫)")

# 顯示部分回應內容
content = sample['reply_content']
# 計算有幾個 <code> 分段
code_count = content.count('<code>')
print(f"回應分段數: {code_count} 段")

# 顯示第一段
first_code_start = content.find('<code>') + 6
first_code_end = content.find('</code>', first_code_start)
first_segment = content[first_code_start:first_code_end]
if len(first_segment) > 100:
    print(f"第一段: {first_segment[:100]}...")
else:
    print(f"第一段: {first_segment}")

print("\n【測試案例】")
print("會員輸入: '提现怎么久我都不敢再玩了'")
print("匹配關鍵詞: '提现怎么久' (包含匹配)")
print("觸發: 第一階段安慰回應（10種不同安慰話術）")

# 創建測試批次（只包含提款相關）
print("\n創建測試批次...")
withdrawal_items = [item for item in output_data if '提' in item['key_word'] or '款' in item['key_word']]
test_file = 'yca_contain_test.json'
with open(test_file, 'w', encoding='utf-8') as f:
    json.dump(withdrawal_items, f, ensure_ascii=False, indent=2)

print(f"提款相關測試: {test_file}, {len(withdrawal_items)} 條")

print("\n=== 重要設定說明 ===")
print("✅ is_regex_model: False (不使用正則，使用包含匹配)")
print("✅ is_ignore_case: True (忽略大小寫)")
print("✅ key_word: 多個關鍵詞用空格分隔")
print("✅ reply_content: 多個回應用 <code> 分段包裝")
print("✅ 匹配邏輯: 會員訊息包含任一關鍵詞即觸發")