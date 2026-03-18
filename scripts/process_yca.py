import json
import re

# 讀取檔案
with open('yca_input.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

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

# 為每條話術推測觸發關鍵字
for item in data:
    title = item.get('话术标题', '')
    answer = item.get('话术答案', '')
    
    # 根據話術內容推測關鍵字
    if title == '提供账号':
        keywords = ['账号', '会员号', 'ID', '帐号', '会员账号', '提供账号']
    elif title == '请问还有':
        keywords = ['还有问题', '其他问题', '还有吗', '其他', '别的']
    elif title == '视频录制步骤':
        keywords = ['视频录制', '录屏', '录制视频', '怎么录', '录制步骤']
    elif title == '查询会员等级':
        keywords = ['会员等级', '等级查询', '什么等级', '等级多少', '查看等级']
    elif title == '建议使用【NO钱包或USDT】':
        keywords = ['充值方式', '怎么充值', '存款方式', '推荐充值', 'NO钱包', 'USDT']
    elif title == '表达意思不清晰':
        keywords = ['什么意思', '没听懂', '不明白', '不清楚', '解释一下']
    elif title == '注单号提供':
        keywords = ['注单号', '注单查询', '查询注单', '注单问题', '注单']
    elif title == '没查到注单':
        keywords = ['没查到', '查不到', '找不到注单', '注单不存在']
    elif title == '坚持不给帐号':
        keywords = ['不给账号', '不提供账号', '为什么需要账号', '账号隐私']
    elif title == '问题不在服务范围':
        keywords = ['其他问题', '非服务范围', '不能处理', '超出权限']
    elif title == '问会员还在屏幕前吗':
        keywords = ['在吗', '还在吗', '在线吗', '有人吗']
    elif title == '欢迎语':
        keywords = ['你好', '在吗', '客服', '有人吗', 'hi', 'hello']
    elif title == '存款到账':
        keywords = ['存款到账', '存款成功', '钱到了吗', '存款没到']
    elif title == '优惠已派发':
        keywords = ['优惠到了吗', '彩金到了吗', '派发了吗', '优惠没到']
    elif title == '长时间未回复中断':
        keywords = ['长时间未回复', '断线', '掉线', '自动中断']
    elif title == '无法提款-提供截图':
        keywords = ['无法提款', '提款失败', '提现不了', '不能提款']
    elif title == '无法充值-提供截图':
        keywords = ['无法充值', '存款失败', '充不了', '不能存款']
    elif title == '为什么重新要帐号':
        keywords = ['为什么又要账号', '重复要账号', '还要账号']
    elif title == '✨ NO钱包：极致支付体验 ✨':
        keywords = ['NO钱包介绍', 'NO钱包好处', 'NO钱包优势', '推荐NO钱包']
    elif title == '【数字钱包】渠道':
        keywords = ['数字钱包', '钱包渠道', '支持钱包', '有哪些钱包']
    elif title == '【卡密充值】渠道':
        keywords = ['卡密充值', '点卡充值', '卡密渠道', '有哪些卡密']
    elif title == '稍等1':
        keywords = ['稍等', '等一下', '正在处理', '处理中']
    elif title == '稍等2':
        keywords = ['转交处理', '提交查询', '正在查询']
    elif title == '稍等3':
        keywords = ['理解心情', '焦急等待', '耐心等待']
    elif title == '稍等4请耐心等候':
        keywords = ['加急查询', '耐心等候', '稍作休息']
    elif title == '稍等5正在查询中':
        keywords = ['查询需要时间', '保留对话框', '稍后通知']
    elif title == '稍等6请耐心等候':
        keywords = ['暂时没回复', '还没回复', '等待回复']
    elif title == '稍等7正加急处理':
        keywords = ['需要时间核实', '加紧跟进', '耐心等待']
    elif title == '稍等8优先处理中':
        keywords = ['咨询人多', '优先处理', '久等了']
    elif title == '光临结束':
        keywords = ['结束对话', '谢谢', '再见', '拜拜']
    elif title == '时间过长':
        keywords = ['长时间未回复', '关闭对话', '自动关闭']
    elif title == '服务结束':
        keywords = ['服务结束', '咨询结束', '对话结束']
    elif title == '客气结束':
        keywords = ['谢谢', '感谢', '客气了', '不客气']
    elif title == '财务审核完毕待转帐':
        keywords = ['审核通过', '待转账', '什么时候到账', '审核完了']
    elif title == '财务结算时间':
        keywords = ['结算时间', '23:45-00:10', '延迟到账', '存款延迟']
    elif title == '财务结算时间-重新提交取款申请':
        keywords = ['重新提交取款', '结算时间取款', '取款失败结算时间']
    elif title == '稍等1':
        keywords = ['财务查询', '财务处理', '提交财务']
    elif title == '稍等2':
        keywords = ['财务转交', '财务查询中', '财务处理中']
    elif title == '稍等3':
        keywords = ['财务焦急', '财务耐心等待', '财务跟进']
    elif title == '稍等4请耐心等候':
        keywords = ['财务加急', '财务耐心', '财务休息']
    elif title == '稍等5正在查询中':
        keywords = ['财务查询时间', '财务保留对话框', '财务稍后通知']
    elif title == '稍等6正在查询中':
        keywords = ['财务没回复', '财务等待回复', '财务核实中']
    elif title == '稍等7正加急处理':
        keywords = ['财务核实时间', '财务加紧', '财务耐心']
    elif title == '稍等8优先处理中':
        keywords = ['财务咨询人多', '财务优先处理', '财务久等']
    elif title == '解释时间在结算时间-重新取款申请':
        keywords = ['取款时间结算', '重新提交取款申请', '结算时间取款失败']
    elif title == '【支付宝安全服务24小时后到账】通知':
        keywords = ['支付宝24小时', '安全服务', '24小时到账', '支付宝延迟']
    elif title == '电子回单非支付宝官方再次提供':
        keywords = ['电子回单', '非官方回单', '重新提供回单']
    elif title == '在线支付-空单':
        keywords = ['在线支付空单', '支付成功没到', '支付宝详情视频']
    elif title == '夜间银联风控更换取款方式':
        keywords = ['夜间风控', '银联风控', '更换取款方式', '夜间取款失败']
    elif title == '邮箱回执单【】':
        keywords = ['邮箱回执单', '电子回单', '支付宝回执单']
    elif title == '钱包提款存提不同人视频认证':
        keywords = ['存提不同人', '视频认证', '手持身份证视频']
    elif title == '新合兴-邮箱回执单toppppp147@gmail.com':
        keywords = ['新合兴回执单', 'toppppp147@gmail.com', '特定邮箱回执']
    elif title == '警告-一充一提':
        keywords = ['一充一提', '频繁存取', '违反条例', '警告']
    elif title == 'P图警告':
        keywords = ['P图', '虚假截图', '交易截图造假', '人工加工']
    elif title == '支付宝转账步骤':
        keywords = ['支付宝转账', '怎么转账', '转账步骤', '支付宝操作']
    elif title == '支付明细截图':
        keywords = ['支付截图', '交易明细', '成功时间截图', '存款截图']
    elif title == '订单超时支付重新存款':
        keywords = ['订单超时', '超时支付', '重新存款', '支付超时']
    elif title == '充值修改支付方式所以无法到账':
        keywords = ['修改支付方式', '自行修改渠道', '无法到账', '修改充值']
    elif title == '充值修改支付方式所以无法到账2':
        keywords = ['修改方式支付', '没按步骤支付', '擅自修改支付']
    elif title == '正常存款处理时间':
        keywords = ['存款处理时间', '多久到账', '存款要多久', '5-15分钟']
    elif title == '再催存款':
        keywords = ['再催一下', '存款还没到', '还在处理吗', '催促存款']
    elif title == '在线支付-话费跳转支付宝':
        keywords = ['话费充值', '跳转支付宝', '删除旧号码', '充值号码']
    elif title == '在线支付查询不到订单1':
        keywords = ['查询不到订单', '没查到存款', '订单不存在', '存款没记录']
    elif title == '在线支付-重要提示':
        keywords = ['重要提示', '支付提示', '不要修改金额', '不要重复支付']
    elif title == '存款人不一致提供手持验证':
        keywords = ['存款人不一致', '姓名不一致', '手持验证', '双人视频']
    elif title == '存款到帐2':
        keywords = ['存款到账2', '存款成功2', '刷新页面', '存款已到']
    elif title == '存款到账':
        keywords = ['存款到账', '存款成功', '钱到了', '到账了']
    elif title == '存款到账3-长时才到':
        keywords = ['长时间等待', '久等存款', '存款终于到', '长时间到账']
    elif title == '存款延迟到帐原因':
        keywords = ['存款延迟', '为什么延迟', '延迟原因', '银行延迟']
    elif title == '存款重复及修改正在跟进':
        keywords = ['重复支付', '修改支付', '正在跟进', '跟进款项']
    elif title == '询问支付宝/微信存款':
        keywords = ['支付宝存款', '微信存款', '风险提示', '网银存款']
    elif title == '恶意投诉 回调':
        keywords = ['恶意投诉', '回调', '风控加强', '核实添加']
    elif title == '索要截图':
        keywords = ['提供截图', '存款截图', '交易明细截图', '支付截图']
    elif title == '继续再催存款':
        keywords = ['继续催促', '业务人多', '加急处理', '耐心等候']
    elif title == '微信转账步骤':
        keywords = ['微信转账', '微信操作', '转账到银行卡', '微信步骤']
    elif title == '什么时候、能不能取款？':
        keywords = ['什么时候取款', '能不能取款', '取款条件', '一倍流水']
    elif title == '出款财务说冲正退回':
        keywords = ['冲正退回', '业务原因', '无法汇出', '更换取款方式']
    elif title == '网银风控':
        keywords = ['网银风控', '银行退回', '更换银行卡', '出款失败']
    elif title == '更换取款卡':
        keywords = ['更换取款卡', '银行卡停用', '频繁风控', '不同银行卡']
    elif title == '到账时间':
        keywords = ['到账时间', '多久到账', '提款时间', '30分钟内']
    elif title == '取款已审核又著急游戏':
        keywords = ['着急游戏', '取消取款', '退回游戏账户', '银行出款排序']
    elif title == '取款时间等待1':
        keywords = ['取款时间', '3-15分钟', '依序处理', '稍作休息']
    elif title == '取款时间等待10':
        keywords = ['理解心情', '一直跟进', '信任我们', '尽速出款']
    elif title == '取款时间等待2':
        keywords = ['出款人多', '游戏火红', '爆奖', '耐心等待']
    elif title == '取款时间等待3':
        keywords = ['提现订单多', '订单堆积', '依序处理', '耐心等候']
    elif title == '取款时间等待4':
        keywords = ['提款人多', '汇出需要时间', '催促了', '稍晚查询']
    elif title == '取款时间等待5':
        keywords = ['有印象', '一直跟进', '哥哥耐心', '感谢']
    elif title == '取款时间等待6':
        keywords = ['提款处理中', '系统审核', '需要时间', '耐心等待']
    elif title == '取款时间等待7':
        keywords = ['提款人多', '火速处理', '耽误时间', '多加谅解']
    elif title == '取款时间等待8':
        keywords = ['老会员', '多一点时间', '耐心等候', '信任']
    elif title == '取款时间等待9':
        keywords = ['超过1小时', '出款慢', '取款人多', '需要时间']
    elif title == '取款骂脏话':
        keywords = ['骂脏话', '不文明语言', '文明沟通', '无法查看问题']
    elif title == '取款着急等待安慰2':
        keywords = ['热门赛事', '提款人多', '相关部门时间', '成功出款']
    elif title == '幸运的钱包体验官':
        keywords = ['钱包体验官', '幸运被选', '神秘彩金', '任意钱包提现']
    elif title == '流水更新':
        keywords = ['流水更新', '不是时时更新', '15~20分钟', '数据更新']
    elif title == '流水更新中':
        keywords = ['注单数据', '多平台', '数据传输', '20分钟更新']
    elif title == '流水更新完':
        keywords = ['流水已更新', '刷新页面', '多平台运行', '等待更新']
    elif title == '流水没完成':
        keywords = ['流水没完成', '还差流水', '有效投注流水', '完成流水']
    elif title == '重新出':
        keywords = ['重新出款', '网络原因', '退回出款账户', '重新处理']
    elif title == '领取了优惠流水不足':
        keywords = ['领取优惠', '流水不足', '还需流水', '继续游戏']
    elif title == '提供回单重新确认':
        keywords = ['电子回单', '重新确认', '收支记录', '重新核实']
    elif title == '提款分两笔转出1':
        keywords = ['分两笔转出', '分批出款', '陆续到账', '银行额度']
    elif title == '提款分两笔转出2':
        keywords = ['分笔取款', '取款成功', '等待到账', '1小时未到']
    elif title == '提款分两笔转出-安慰1':
        keywords = ['分批出款', '银行额度', '陆续到账', '确认额度']
    elif title == '提款失败退回到主账户':
        keywords = ['提款失败', '网络波动', '退回主账户', '重新提款']
    elif title == '提款安慰1':
        keywords = ['不要紧张', '网站信誉', '出款方式不同', '耐心等待']
    elif title == '提款安慰2':
        keywords = ['稍作休息', '查询银行卡', '未收到联系客服', '提交查询']
    elif title == '提款成功':
        keywords = ['提款成功', '注意查收', '游戏愉快', '盈利多多']
    elif title == '提款成功1':
        keywords = ['久等了', '处理完毕', '刷新账户', '查看']
    elif title == '提款成功2':
        keywords = ['久等了', '取款成功', '留意银行卡', '额度']
    elif title == '提款成功3':
        keywords = ['核实处理', '银行延迟', '耐心等待', '1小时未到']
    elif title == '提款成功4':
        keywords = ['处理完毕', '核对金额', '注意查收', '游戏愉快']
    elif title == '提款批准没到账':
        keywords = ['批准没到账', '银行结算', '网络延迟', '重新出款']
    elif title == '提款时间等待-夜间缓慢':
        keywords = ['夜间缓慢', '银行卡出款慢', '耐心等待到账', '夜间到账']
    elif title == '提款时间等待-抱怨':
        keywords = ['抱怨', '高质量玩家', '宝贵意见', '支持爱护']
    elif title == '提款时间等待-热门赛事':
        keywords = ['热门赛事', '提款会员多', '相关部门时间', '成功出款']
    elif title == '提款延迟到账':
        keywords = ['提款延迟', '30分钟内', '提款人多', '成功出款']
    elif title == '提款显示提交处理中':
        keywords = ['提交处理中', '取款人数多', '依序处理', '刷新银行卡']
    elif title == '提款通道进行临时修复':
        keywords = ['提款通道修复', '临时修复', '修复完毕', '依序处理']
    elif title == '无法取消提款':
        keywords = ['无法取消', '银行出款中', '刷新银行卡', '取消不了']
    elif title == '取消提款1':
        keywords = ['取消提款', '提交财务', '申请取消', '稍等一下']
    elif title == '取消提款2':
        keywords = ['已取消', '刷新账户', '取消成功', '查看']
    elif title == '急著游戏让会员取消提款':
        keywords = ['着急游戏', '取消取款', '出款人多', '依序处理']
    elif title == '❗️❗️重要防诈骗提醒❗️❗️':
        keywords = ['防诈骗', '重要提醒', '验证码', '诈骗']
    elif title == '365钱包':
        keywords = ['365钱包', '钱包下载', '下载链接', '谷歌浏览器']
    elif title == 'C币钱包':
        keywords = ['C币钱包', 'CBPay', '钱包下载', '下载链接']
    elif title == 'JD钱包':
        keywords = ['JD钱包', '钱包下载', '下载链接', '谷歌浏览器']
    elif title == 'K豆钱包':
        keywords = ['K豆钱包', '钱包下载', '下载链接', '谷歌浏览器']
    elif title == 'NO钱包':
        keywords = ['NO钱包', '钱包下载', '下载链接', '谷歌浏览器']
    elif title == 'No钱包出现【订异常提醒*013007】':
        keywords = ['订异常提醒', '013007', 'NO钱包异常', '系统提示']
    elif title == 'NO钱包网页版':
        keywords = ['NO钱包网页版', '网页版下载', '下载链接', '谷歌浏览器']
    elif title == 'No钱包使用方法':
        keywords = ['NO钱包使用', '使用方法', '怎么用NO钱包', '操作步骤']
    elif title == 'NO钱包的相关信息':
        keywords = ['NO钱包信息', '钱包账号', '唯一地址', '截图']
    elif title == 'OKPay':
        keywords = ['OKPay', '钱包下载', '下载链接', '谷歌浏览器']
    elif title == '网站上绑定的钱包地址需一致才会到帐':
        keywords = ['钱包地址一致', '绑定地址', '到账条件', '地址一致']
    elif title == '自行解除重新绑定【NO钱包】':
        keywords = ['解除绑定', '重新绑定', 'NO钱包绑定', '游戏商绑定']
    elif title == '忘记钱包核实身分后提供原提款过地址':
        keywords = ['忘记钱包', '原绑定地址', '提款地址', '仔细回忆']
    elif title == '波币钱包':
        keywords = ['波币钱包', '钱包下载', '下载链接', '谷歌浏览器']
    elif title == '购宝钱包':
        keywords = ['购宝钱包', '钱包下载', '下载链接', '谷歌浏览器']
    elif title == '绑定NO钱包':
        keywords = ['绑定NO钱包', '怎么绑定', '充值绑定', '实名绑定']
    elif title == '若明明有到帐一直说没有，让核实身分':
        keywords = ['资金安全', '核实身份', '提供资料', '账户安全']
    elif title == '说钱包提款没到帐实际有到':
        keywords = ['钱包没到账', '实际有到', '到账时间', '绑定地址']
    elif title == '钱包上传虚假截图冻结警告':
        keywords = ['虚假截图', '上传假图', '冻结警告', '无法支付']
    elif title == '钱包说明1':
        keywords = ['钱包说明', '一对一转账', '真实用户', '交易速度']
    elif title == '钱包说明2':
        keywords = ['钱包买卖', '市场需求', '拆开售卖', '增加收款方式']
    elif title == '钱包商城挂单卖币时间过长':
        keywords = ['挂单卖币', '时间过长', '订单排名', '撤销重挂']
    elif title == '钱包提款没人交易':
        keywords = ['没人交易', '刷新页面', '拆开售卖', '增加收款方式']
    elif title == '钱包提款被冻结':
        keywords = ['钱包冻结', '提款冻结', '冻结提示', '截图']
    elif title == '钱能钱包':
        keywords = ['钱能钱包', '提款成功', '自行出售', '收款方式']
    elif title == '钱能钱包':
        keywords = ['钱能钱包下载', '下载链接', '谷歌浏览器', '钱包下载']
    elif title == '骗单':
        keywords = ['骗单', '不诚实交易', '系统修正', '钱包客服']
    elif title == '数字钱包交易的好处':
        keywords = ['数字钱包好处', '规避风控', 'C2C买卖', '银行风控']
    elif title == 'USDT存款':
        keywords = ['USDT存款', '怎么存USDT', '提现USDT', '链上提现']
    elif title == 'USDT卖出':
        keywords = ['USDT卖出', '怎么卖USDT', '出售USDT', '收款方式']
    elif title == '下载交易所手机系统谘询':
        keywords = ['安卓苹果', '手机系统', '什么手机', '下载交易所']
    elif title == '为什么使用虚拟货币':
        keywords = ['为什么用虚拟货币', 'USDT好处', '大额无忧', '规避风控']
    elif title == '币安ios下载':
        keywords = ['币安ios', '苹果下载', 'TestFlight', '海外Apple ID']
    elif title == '币安提币明细':
        keywords = ['币安提币', '提币明细', '历史纪录', '提现详情']
    elif title == '火币ios下载':
        keywords = ['火币ios', '苹果下载', '海外Apple ID', 'Huobi下载']
    elif title == '使用哪个交易所':
        keywords = ['哪个交易所', '欧易币安火币', '交易所选择', '用什么交易所']
    elif title == '欧易ios下载':
        keywords = ['欧易ios', '苹果下载', 'TestFlight', '海外Apple ID']
    elif title == '欧易提币明细':
        keywords = ['欧易提币', '提币明细', '最近记录', '提现明细']
    elif title == '购买USDT':
        keywords = ['购买USDT', '怎么买USDT', '买币流程', '付款方式']
    elif title == '特别注意事项':
        keywords = ['注意事项', '转账备注', '大于5万', '分批支付']
    elif title == '请勿直接打开下载链接':
        keywords = ['不要直接打开', '复制链接', '浏览器下载', '谷歌浏览器']
    elif title == '虚拟货币存款优惠':
        keywords = ['虚拟货币优惠', '入款2%', '存款优惠', 'USDT优惠']
    elif title == '虚拟货币存款流程':
        keywords = ['虚拟货币存款', '存款流程', 'USDT存款步骤', '买币提币']
    elif title == '虚拟货币没有自动到帐':
        keywords = ['没有自动到账', '手续费', '实际到账数量', '订单数量']
    elif title == '虚拟货币是什么':
        keywords = ['虚拟货币', 'USDT是什么', '加密货币', 'Tether']
    elif title == '工商农业风控':
        keywords = ['工商银行', '农业银行', '风控禁止', '不要使用']
    elif title == '工商和农业-银行卡冻结':
        keywords = ['工商农业冻结', '银行卡冻结', '自行咨询', '银行处理']
    elif title == '会员反应【工商】【农业】风控':
        keywords = ['工商农业风控', '金融风控', '电子回执单', '自然解冻']
    elif title == '建议谘询下银行洽询':
        keywords = ['银行卡问题', '咨询银行', '无法处理', '银行洽询']
    elif title == '银行卡问题，可通过本人所持该银行卡致电或者至银行柜台处理':
        keywords = ['银行卡问题处理', '致电银行', '银行柜台', '在线客服不处理']
    elif title == '银行卡冻结2':
        keywords = ['银行卡冻结处理', '买卖游戏装备', '虚拟宝物交易', '不清楚对方']
    elif title == '银行卡冻结-提供装备去银行谘询':
        keywords = ['银行卡冻结咨询', '游戏装备图', '银行咨询', '出售装备']
    elif title == '银行卡冻结温馨提醒':
        keywords = ['银行卡风控', '存提频繁', '不同银行卡', '减少次数']
    elif title == '银行卡被冻结1':
        keywords = ['银行卡冻结影响', '分开使用', '存提账户分开', '提高金额']
    elif title == '银行卡被冻结2':
        keywords = ['银行卡冻结停用', '频繁风控', '钱包虚拟货币', '不同银行卡']
    elif title == '银行卡被冻结3':
        keywords = ['银行卡冻结解释', '买卖游戏装备', '不清楚情况', '虚拟宝物交易']
    elif title == '银行卡被冻结4':
        keywords = ['银行卡解冻', '开户行', '银行热线', '冻结期限']
    elif title == '银行卡被冻结5':
        keywords = ['银行卡冻结说明', '买卖装备', '不清楚对方', '虚拟交易']
    elif title == '银行卡被冻结6':
        keywords = ['银行卡危险账户', '其他会员反馈', '资金安全', '不同银行卡']
    elif title == '支付宝':
        keywords = ['支付宝', '微信存款', '数字钱包', '买卖币交易']
    elif title == '支付宝/微信取款':
        keywords = ['支付宝取款', '微信取款', '不支持直接取款', '数字钱包收款']
    elif title == '卡密充值注意事项':
        keywords = ['卡密充值注意', '骗子商店', '余额盗刷', '推荐数字钱包']
    elif title == '卡密充值被使用-不补':
        keywords = ['卡密被使用', '假卡', '自行承担', '不要使用点卡']
    elif title == '卡密充值被使用-让存给补1':
        keywords = ['卡密假卡', '钱包存款补', '同等金额', '不再使用点卡']
    elif title == '卡密充值被使用-让存给补2':
        keywords = ['卡密已使用', '钱包存款补', '同等金额', '不再承担']
    elif title == '卡密充值被使用-质疑网站':
        keywords = ['质疑网站', '不会使用点卡', '充值成功立即到', '推荐NO钱包']
    elif title == '卡密存款核实不到无法添加':
        keywords = ['卡密核实不到', '正确方式充值', '无法添加', '核销不到']
    elif title == '未上传卡密-重新上传':
        keywords = ['未上传卡密', '重新上传', '提交卡密', '通知客服']
    elif title == '申请订单没有输入卡密':
        keywords = ['没输入卡密', '核销动作', '遇到问题', '提交卡密']
    elif title == '核实不到订单安抚1':
        keywords = ['订单争议', '咨询商家', '无法处理', '多加谅解']
    elif title == '核实不到相符合的订单号1':
        keywords = ['核实不到订单', '重复支付', '其他会员账号', '订单号不符']
    elif title == '请提供订单截图':
        keywords = ['提供订单截图', '购买成功截图', '带有时间', '账单详情']
    elif title == '超时付款-财务让申请退款1':
        keywords = ['超时付款', '申请退款', '联系商家', '自行退款']
    elif title == '网站介绍':
        keywords = ['网站介绍', '公司介绍', '什么网站', '平台介绍']
    elif title == '网站安全':
        keywords = ['网站安全', 'https', 'SSL加密', '信息安全']
    elif title == '网站成立':
        keywords = ['网站成立', '2011年', '菲律宾执照', '政府监管']
    elif title == '网站信誉1':
        keywords = ['网站信誉', '公平公正', 'A+保证', '不会有弊端']
    elif title == '网站信誉2':
        keywords = ['网站信誉老平台', '小额娱乐', '考察信誉', '亲身体验']
    elif title == '你们网站好吗1':
        keywords = ['网站好吗', '选择平台', '公平公正', '小额体验']
    elif title == '你们网站好吗2':
        keywords = ['网站好吗选择', '游戏可选性', '小额娱乐', '考察信誉']
    elif title == 'IP位置不在服务范围':
        keywords = ['IP不在服务范围', '地区限制', '不接受注册', '关闭对话']
    elif title == '公司产品':
        keywords = ['公司产品', '体育赛事', '真人视讯', '电子游艺']
    elif title == '未成年禁用帐户劝退':
        keywords = ['未成年', '禁止参与', '限制处理', '法律法规']
    elif title == '多开帐号可以吗？':
        keywords = ['多开账号', '重复开户', '系统停用', '权益损失']
    elif title == '询问无法登入系统提示':
        keywords = ['无法登入', '系统提示', '浏览器缓存', '错误提示']
    elif title == '询问联系信息':
        keywords = ['联系信息', '邮箱', '手机号', '微信号']
    elif title == '客服系统IP问题':
        keywords = ['客服IP', '系统认证', '东南亚', '政府执照']
    elif title == '游戏平台维护中，维护时间待定':
        keywords = ['平台维护', '维护时间', '待定', '耐心等待']
    elif title == '威胁时间':
        keywords = ['威胁时间', '观察完毕', '自动解除', '耐心等待']
    elif title == '威胁举报':
        keywords = ['威胁举报', '账号异常', '系统检测', '观察恢复']
    elif title == '多帐号保留一个帐号，想转移其他金额拒绝':
        keywords = ['多账号套优惠', '违反条例', '扣除金额', '保留一个账号']
    elif title == '多帐号选择其中一个，其他禁用':
        keywords = ['多账号选择', '重复开户', '选择保留', '其他禁用']
    elif title == '请您后续使用该帐号，其他冻结':
        keywords = ['后续使用账号', '其他冻结', '提交冻结', '谢谢']
    elif title == '不享有返水1':
        keywords = ['不享有返水', '账号异常', '系统观察', '恢复返水']
    elif title == '不享受返水2':
        keywords = ['不享受返水', '优惠中心', '无法介入', '站内通知']
    elif title == '不享受返水3':
        keywords = ['不享受优惠', '账号异常', '系统观察', '恢复优惠']
    elif title == '打水10倍水+指定平台':
        keywords = ['打水10倍', '指定平台', '随机抽测', '投注情况']
    elif title == '打水10倍流水':
        keywords = ['打水10倍流水', '随机抽测', '完成流水', '取款']
    elif title == '打水可以取款（日上限）':
        keywords = ['打水取款', '每日上限1万', '账号异常', '观察恢复']
    elif title == '打水安抚1':
        keywords = ['打水安抚', '莫大困扰', '持续跟进', '最新消息']
    elif title == '打水安抚2':
        keywords = ['打水安抚2', '宝贵意见', '提交反馈', '稍作休息']
    elif title == '打水检测多久':
        keywords = ['打水检测多久', '不清楚', '平台抽测', '审核完毕']
    elif title == '打水检测原因1':
        keywords = ['打水检测原因', '例行风控', '审核中', '无法出款']
    elif title == '打水检测原因2':
        keywords = ['打水检测原因2', '随机抽测', '游戏体验', '即时跟催']
    elif title == '多帐号，后台冻结':
        keywords = ['多账号后台冻结', '账号异常', '系统观察', '恢复权力']
    elif title == '低流水让完成流水':
        keywords = ['低流水', '完成流水', '账户风险', '确保权益']
    elif title == '帐号冻结不解除':
        keywords = ['账号冻结不解除', '观察完毕', '自动解除', '耐心等待']
    elif title == '投注异常取款卡着2':
        keywords = ['投注异常取款', '随机抽测', '无法派发', '抽测完毕']
    elif title == '投注异常取款卡著3':
        keywords = ['投注异常取款3', '随机抽测', '游戏体验', '即时跟催']
    elif title == '投注异常取款卡著4':
        keywords = ['投注异常取款4', '审核内容不清楚', '审核完毕通知', '进一步协助']
    elif title == '投注异常取款卡著5':
        keywords = ['投注异常取款5', '平台抽测', '异常现象', '审核完毕通知']
    elif title == '套利及非娱乐性质不给优惠':
        keywords = ['套利非娱乐', '不给优惠', '风控审核', '暂时无法服务']
    elif title == '退本金劝退不让玩':
        keywords = ['退本金', '扣除盈利', '保留本金', '账号观察']
    elif title == '禁止领取优惠':
        keywords = ['禁止领取优惠', '异常操作', '套取优惠', '不享有权益']
    elif title == '禁止领取优惠可以正常进行游戏1':
        keywords = ['禁止优惠可游戏', '账号异常', '观察恢复', '正常游戏']
    elif title == '禁止领取优惠可以正常进行游戏2':
        keywords = ['禁止优惠可游戏2', '异常现象', '检测内容不清楚', '通知']
    elif title == '不给领取佣金':
        keywords = ['不给佣金', '重复开户', '套取佣金', '重点观察']
    elif title == '全民代理推荐好友开宝箱':
        keywords = ['全民代理', '推荐好友', '开宝箱', '推广赚钱']
    elif title == '月免费礼金':
        keywords = ['月免费礼金', '月回馈彩金', '15号17:00', 'NO钱包取款']
    elif title == '月免费礼金-申请方式':
        keywords = ['月免费礼金申请', '一键领取', '优惠综合', '领取方式']
    else:
        # 預設關鍵字
        keywords = [title]
    
    # 選擇第一個關鍵字作為主要觸發詞
    key_word = keywords[0] if keywords else title
    
    # 建立輸出項目
    item = base.copy()
    item['id'] = start_id
    item['key_word'] = key_word
    item['reply_content'] = f'<code>{answer}</code>'
    
    outputs.append(item)
    start_id -= 1

# 輸出 JSON
output_file = 'yca_output.json'
with open(output_file, 'w', encoding='utf-8') as f:
    json.dump(outputs, f, ensure_ascii=False, indent=2)

print(f'已生成 {len(outputs)} 條記錄到 {output_file}')
print(f'最後一個 ID: {start_id + 1}')