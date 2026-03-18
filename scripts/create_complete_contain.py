import json

print("創建完整的『訊息包含』模式話術表...")

# 定義完整的提款安慰回應（你提供的）
withdrawal_responses = [
    # 第一階段
    "一般取款时间财务中心处理是3-15分钟，财务中心正在依序处理中，建议您目前可以先行稍作休息，耐心等待一下。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
    "您的心情客服理解，也会一直为您跟进您的款项，目前网站财务中心确实正在依序处理您的款项，您也是网站游戏一段时间的会员了，还请您把心交给我们、信任我们，财务中心一定会尽速为您出款的，还请您安心。",
    "您好，因为网站游戏火红爆奖，出款人数较多，财务中心目前正在依序处理，还请您耐心等待一下。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
    "由于提现订单较多，导致提现订单堆积，财务中心正在依序处理中，请您再耐心等候一下。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
    "由于提款人较多，财务中心汇出也需要一点时间，已经为您催促了，请您稍晚查询一下您的提款银行卡，谢谢。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
    "您好，您于稍早进线时客服有服务到您，对您是有印象的，目前也是一直有帮您跟进的，还请哥哥您先耐心等待一下，感谢您。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
    "查询到您的提款正在处理中，由于取款是系统自动审核，需要一定的时间，还请您耐心等待一会。\n※建议您使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。",
    "由于提款人较多，财务中心正在火速处理当中， 耽误您的宝贵时间给您带来不便还请您多加谅解。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
    "您也是网站游戏一段时间的会员了，目前财务中心需要多一点时间进行处理，还请您耐心等候一下。\n※建议使用【NO钱包或USDT】充值提现 ✅ 高成功率的充值体验 充值提现秒到 ✅ 额外彩金回馈 ✅ 有效规避风控。★同时也可参与众多优惠活动★",
    "您也是网站游戏一段时间的会员了，我们网站确实很少出现超过1小时多尚未完成出款的情况，目前确实取款人数较多财务中心需要多一点时间进行处理，还请您耐心等候一下。",
    
    # 第二階段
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

# 創建基礎模板
def create_item(item_id, key_word, responses, category="提款安慰"):
    """創建訊息包含模式的項目"""
    
    # 將回應用 <code> 分段包裝
    formatted_responses = []
    for response in responses:
        formatted_responses.append(f"<code>{response}</code>")
    
    # 合併所有分段
    reply_content = "\n\n".join(formatted_responses)
    
    return {
        "id": item_id,
        "key_word": key_word,
        "is_text_match": True,
        "is_display_name_match": False,
        "is_sticker_pack_name_match": False,
        "is_regex_model": False,  # 重要：不使用正則
        "is_ignore_case": True,   # 重要：忽略大小寫
        "is_ignore_admin": False,
        "is_ignore_ordinary_members": False,
        "reply_content": reply_content,
        "reply_buttons": [],
        "del_key_word_msg_time": -1,
        "del_reply_msg_time": -1,
        "is_reply_confirm": False,
        "limit_sender_type": "nothing",
        "limit_sender_time": 0,
        "category": category,
        "notes": "訊息包含模式：會員輸入包含任一關鍵詞即觸發"
    }

# 創建話術項目
output_data = []
current_id = 500  # 從500開始

# 1. 主要提款抱怨（完整24種回應）
print("創建主要提款抱怨話術...")
main_withdrawal = create_item(
    current_id,
    "提现怎么久 提现慢 提款慢 不敢再玩 太久 怎么这么久 还没到账 还没收到 什么时候到 急死了 等好久 为什么这么慢",
    withdrawal_responses,
    "提款安慰-完整版"
)
output_data.append(main_withdrawal)
current_id -= 1

# 2. 分階段提款安慰（如果需要分階段）
print("創建分階段提款安慰...")
# 第一階段（前10個回應）
stage1 = create_item(
    current_id,
    "提现怎么久 提现慢 提款慢 不敢再玩",
    withdrawal_responses[:10],
    "提款安慰-第一階段"
)
output_data.append(stage1)
current_id -= 1

# 第二階段（後14個回應）
stage2 = create_item(
    current_id,
    "还没到账 还没收到 什么时候到 急死了 等好久",
    withdrawal_responses[10:],
    "提款安慰-第二階段"
)
output_data.append(stage2)
current_id -= 1

# 3. 其他常見問題
common_issues = [
    {
        "category": "存款問題",
        "keywords": "存款没到 充值未到 钱没到账 存款慢 充值慢",
        "responses": [
            "正在为您查询此笔存款问题，请稍候。财务中心处理存款一般为即时到账。",
            "查询到您的存款正在处理中，由于是系统自动审核，需要一定的时间。",
            "您好，您的存款订单已提交成功，财务中心正在依序处理中。"
        ]
    },
    {
        "category": "流水問題", 
        "keywords": "流水不够 无法取款 流水问题 为什么不能提 流水不足",
        "responses": [
            "查询到您的流水已经更新，请您刷新页面后就可以提款了。",
            "您的游戏流水尚未达到提款要求，建议您继续游戏达到流水要求。",
            "流水更新需要一定时间，建议您等待20-30分钟后再尝试提款。"
        ]
    },
    {
        "category": "帳號問題",
        "keywords": "账号 会员号 ID 忘记密码 无法登录 登不进去",
        "responses": [
            "为了能更好地为您提供服务，请您提供您的【会员帐号】或【ID】。",
            "若您忘记密码，请提供您的会员账号，我们将为您重置密码。",
            "查询到您的账号状态正常，若无法登录可能是网络问题。"
        ]
    },
    {
        "category": "優惠問題",
        "keywords": "优惠 彩金 活动 礼金 怎么领取 有什么活动",
        "responses": [
            "网站目前有众多优惠活动，详情请查看活动页面或咨询在线客服。",
            "您的彩金申请已提交，财务中心审核通过后会为您添加。",
            "生日礼金需要您提供身份证明，审核通过后即可领取。"
        ]
    }
]

print("創建其他常見問題話術...")
for issue in common_issues:
    item = create_item(
        current_id,
        issue["keywords"],
        issue["responses"],
        issue["category"]
    )
    output_data.append(item)
    current_id -= 1

# 輸出完整JSON
output_file = 'yca_complete_contain.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(output_data, f, ensure_ascii=False, indent=2)

print(f'\n已生成 {len(output_data)} 條記錄到 {output_file}')

# 創建測試檔案（只包含主要提款抱怨）
print("\n創建測試檔案...")
test_data = [main_withdrawal]  # 只包含主要提款抱怨
test_file = 'yca_contain_simple_test.json'
with open(test_file, 'w', encoding='utf-8') as f:
    json.dump(test_data, f, ensure_ascii=False, indent=2)

test_size = len(json.dumps(test_data))/1024
print(f"簡單測試: {test_file}, 1條, {test_size:.1f}KB")

# 創建更小的測試（只包含前5個回應）
print("\n創建極小測試檔案...")
tiny_responses = withdrawal_responses[:5]
tiny_item = create_item(
    999,
    "提现慢 不敢再玩",
    tiny_responses,
    "提款安慰-測試版"
)
tiny_data = [tiny_item]
tiny_file = 'yca_contain_tiny_test.json'
with open(tiny_file, 'w', encoding='utf-8') as f:
    json.dump(tiny_data, f, ensure_ascii=False, indent=2)

tiny_size = len(json.dumps(tiny_data))/1024
print(f"極小測試: {tiny_file}, 1條, {tiny_size:.1f}KB")

print("\n=== 重要設定總結 ===")
print("🎯 匹配模式: 『訊息包含』（非正則匹配）")
print("   - is_regex_model: False")
print("   - is_ignore_case: True")
print("   - key_word: 多個關鍵詞用空格分隔")
print("   - 邏輯: 會員輸入包含任一關鍵詞即觸發")
print()
print("📦 回應格式: 多段式 <code> 包裝")
print("   - 每個回應用 <code>...</code> 包裝")
print("   - 多個回應用空行分隔")
print("   - 範例: '<code>回應1</code>\n\n<code>回應2</code>'")
print()
print("🧪 測試建議:")
print("1. 先試: yca_contain_tiny_test.json (最小)")
print("2. 再試: yca_contain_simple_test.json (完整提款抱怨)")
print("3. 最後: yca_complete_contain.json (完整版)")
print()
print("💡 測試輸入: '提现怎么久我都不敢再玩了'")
print("   應該觸發所有包含『提现』、『怎么久』、『不敢』的關鍵詞")