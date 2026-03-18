import json
import re

print("重新處理話術，分析會員會說什麼話來觸發...")

# 讀取原始檔案
with open('yca_input.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"總共 {len(data)} 條話術")

# 定義基礎模板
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

# 分析每條話術，推測會員會說什麼話
for item in data:
    title = item.get('话术标题', '')
    answer = item.get('话术答案', '')
    
    # 根據話術內容推測會員會問什麼
    key_word = ""
    
    # 分析話術內容，推測觸發問題
    if '流水' in answer and '提款' in answer:
        key_word = '流水 提款'
    elif '账号' in answer or '帐号' in answer:
        key_word = '账号 会员号 ID'
    elif '存款' in answer:
        if '未到账' in answer or '没到' in answer:
            key_word = '存款没到 充值未到'
        else:
            key_word = '存款 充值'
    elif '提款' in answer or '取款' in answer:
        if '失败' in answer or '不成功' in answer:
            key_word = '提款失败 取款不成功'
        else:
            key_word = '提款 取款'
    elif '优惠' in answer:
        key_word = '优惠 彩金 活动'
    elif '验证码' in answer:
        key_word = '验证码 收不到短信'
    elif '登录' in answer or '登陆' in answer:
        key_word = '登录不了 无法登录'
    elif '游戏' in answer:
        if '加载' in answer or '卡住' in answer:
            key_word = '游戏加载不了 卡住'
        else:
            key_word = '游戏问题'
    elif '体育' in answer:
        key_word = '体育 赛事 注单'
    elif '注单' in answer:
        key_word = '注单 结算 比分'
    elif '客服' in answer:
        key_word = '客服 联系不上'
    elif '网站' in answer:
        key_word = '网站打不开 无法访问'
    elif '密码' in answer:
        key_word = '密码 忘记密码'
    elif '生日' in answer:
        key_word = '生日礼金 生日优惠'
    elif '月免费礼金' in answer:
        key_word = '月礼金 免费彩金'
    elif '大转盘' in answer:
        key_word = '大转盘 幸运转盘'
    elif '马甲包' in answer:
        key_word = '马甲包 客户端'
    elif '公积金' in answer:
        key_word = '公积金 取出条件'
    elif '电子' in answer:
        key_word = '电子游戏 老虎机'
    elif '回归' in answer:
        key_word = '回归会员 老会员'
    elif '绑定' in answer:
        key_word = '绑定 手机 邮箱'
    elif '查询' in answer:
        key_word = '查询 记录 明细'
    elif '投诉' in answer or '抱怨' in answer:
        key_word = '投诉 抱怨 不满意'
    elif '输钱' in answer or '一直输' in answer:
        key_word = '输钱 一直输 运气不好'
    elif '作假' in answer or '骗人' in answer:
        key_word = '作假 骗人 不公平'
    elif '退款' in answer:
        key_word = '退款 退钱'
    elif '骂人' in answer or '脏话' in answer:
        key_word = '骂人 脏话'
    elif '自杀' in answer:
        key_word = '想自杀 不想活了'
    elif '神秘彩金' in answer:
        key_word = '神秘彩金 额外奖金'
    elif '返水' in answer:
        key_word = '返水 佣金'
    elif '救援金' in answer:
        key_word = '救援金 亏损补助'
    elif '红包' in answer:
        key_word = '红包雨 抢红包'
    elif '签到' in answer:
        key_word = '签到 每日签到'
    elif '特邀' in answer:
        key_word = '特邀 电话邀请'
    elif '彩精灵' in answer:
        key_word = '彩精灵 专员'
    elif '无法登录' in answer:
        key_word = '无法登录 打不开网站'
    elif '防机器人' in answer:
        key_word = '验证码 图片验证'
    elif '二次验证' in answer:
        key_word = '二次验证 Google验证'
    elif '客户端' in answer:
        key_word = '客户端 APP'
    elif '清除缓存' in answer:
        key_word = '清除缓存 卡顿'
    elif '跳转' in answer or '劫持' in answer:
        key_word = '跳转网站 被劫持'
    else:
        # 如果無法推測，使用話術標題的主要關鍵詞
        key_word = title
    
    # 建立輸出項目
    item_output = base.copy()
    item_output['id'] = start_id
    item_output['key_word'] = key_word
    item_output['reply_content'] = f'<code>{answer}</code>'
    
    outputs.append(item_output)
    start_id -= 1

# 輸出 JSON
output_file = 'yca_corrected_final.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(outputs, f, ensure_ascii=False, indent=2)

print(f'已生成 {len(outputs)} 條記錄到 {output_file}')
print(f'最後一個 ID: {start_id + 1}')

# 顯示幾個範例
print('\n範例分析：')
sample_indices = [0, 1, 2, 3, 4, 10, 20, 30, 50, 100]
for idx in sample_indices:
    if idx < len(outputs):
        item = outputs[idx]
        print(f'{idx+1}. ID: {item["id"]}')
        print(f'   會員會問: {item["key_word"]}')
        answer = item["reply_content"]
        # 提取原始答案（去掉<code>標籤）
        raw_answer = answer.replace('<code>', '').replace('</code>', '')
        preview = raw_answer[:80] + '...' if len(raw_answer) > 80 else raw_answer
        print(f'   客服回應: {preview}')
        print()