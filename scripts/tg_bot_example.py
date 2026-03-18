#!/usr/bin/env python3
"""
TG 自動化應答機器人 - 完整範例
使用正則表達式 + 上下文狀態管理
"""

import re
import logging
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Tuple
import json

# 設置日誌
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# ==================== 正則表達式定義（regex101.com 風格） ====================

class RegexPatterns:
    """正則表達式模式定義"""
    
    # 提款相關
    WITHDRAWAL = {
        # 抱怨慢
        "complaint_slow": r"(提现|提款|取款|出款).*?(太|很|非常)?(慢|久|长|长时间|等很久|等不及|不敢再玩|不想玩了)",
        # 查詢狀態
        "query_status": r"(到账|收到|成功|失败|进度|状态|好了吗|到了吗).*(提现|提款|取款)",
        # 緊急催促
        "urgent": r"(急|紧急|快点|马上|立刻|现在就要|立刻马上).*(提现|提款|取款)",
        # 情緒化抱怨
        "angry": r"(骗人|骗子|垃圾|烂网站|差劲|再也不玩|投诉|举报|黑心).*(提现|提款|取款)",
        # 詢問時間
        "ask_time": r"(多久|多少时间|几分钟|几小时|什么时候).*(到账|完成|处理好)",
    }
    
    # 存款相關
    DEPOSIT = {
        "not_received": r"(存款|充值).*(没到|未到|不到|失败|不见了|消失了)",
        "how_to_deposit": r"(怎么|如何|怎样).*(存款|充值|存钱)",
        "ask_deposit_time": r"(存款|充值).*(多久|多少时间|几分钟)",
    }
    
    # 帳號相關
    ACCOUNT = {
        "forgot_password": r"(忘记|忘了|丢失).*(密码|密碼|password)",
        "cant_login": r"(无法|不能|登不).*(登录|登陆|登入|login)",
        "account_query": r"(账号|帐号|会员号|ID).*(查询|查看|找回)",
    }
    
    # 通用
    GENERAL = {
        "greeting": r"(你好|您好|嗨|hello|hi|在吗|在线吗)",
        "thanks": r"(谢谢|感謝|thank you|thanks)",
        "bye": r"(再见|拜拜|bye|goodbye|退出|结束)",
    }

# ==================== 對話狀態定義 ====================

class DialogState(Enum):
    """對話狀態枚舉"""
    WELCOME = "welcome"           # 歡迎狀態
    WITHDRAWAL_COMPLAINT = "withdrawal_complaint"  # 提款抱怨處理中
    DEPOSIT_ISSUE = "deposit_issue"                # 存款問題處理中
    ACCOUNT_PROBLEM = "account_problem"            # 帳號問題處理中
    QUERY_STATUS = "query_status"                  # 查詢狀態中
    RESOLVED = "resolved"                          # 問題已解決

# ==================== 回應話術定義 ====================

class Responses:
    """回應話術庫"""
    
    # 提款抱怨回應（分階段）
    WITHDRAWAL_COMFORT = {
        "stage1": [
            "一般取款时间财务中心处理是3-15分钟，财务中心正在依序处理中，建议您目前可以先行稍作休息，耐心等待一下。",
            "您的心情客服理解，也会一直为您跟进您的款项，目前网站财务中心确实正在依序处理您的款项。",
            "您好，因为网站游戏火红爆奖，出款人数较多，财务中心目前正在依序处理，还请您耐心等待一下。",
            "由于提现订单较多，导致提现订单堆积，财务中心正在依序处理中，请您再耐心等候一下。",
        ],
        "stage2": [
            "还请您千万不要紧张，网站一直都是很有信誉，还请您相信我们。",
            "请您先行稍作休息一下，稍后再查询您的银行卡。",
            "财务已经为您出款成功了，还请您注意查收呢，祝您游戏愉快，盈利多多。",
            "让您久等了，您的款項已为您处理完毕，请您刷新账户查看。",
        ],
        "stage3": [
            "客服会一直持续帮您追踪您的取款，也感谢由于有您这样这样的高质量玩家。",
            "查询到您的提款正在处理中，由于取款是系统自动审核，需要一定的时间。",
            "刚才有帮您查询到您的取款已处理中，目前取款人数较多，财务中心需要依序处理。",
        ]
    }
    
    # 存款問題回應
    DEPOSIT_RESPONSES = [
        "正在为您查询此笔存款问题，请稍候。财务中心处理存款一般为即时到账。",
        "查询到您的存款正在处理中，由于是系统自动审核，需要一定的时间。",
        "您好，您的存款订单已提交成功，财务中心正在依序处理中，请您稍后刷新账户查看即可。",
    ]
    
    # 帳號問題回應
    ACCOUNT_RESPONSES = [
        "为了能更好地为您提供服务，请您提供您的【会员帐号】或【ID】以便为您提交相关部门进行查询。",
        "若您忘记密码，请提供您的会员账号，我们将为您重置密码。",
        "查询到您的账号状态正常，若无法登录可能是网络问题，建议您清除缓存后重试。",
    ]
    
    # 通用回應
    GENERAL_RESPONSES = {
        "greeting": "您好！我是客服助手，有什么可以帮您的吗？",
        "thanks": "不客气！这是我们应该做的，祝您游戏愉快！",
        "bye": "感谢您的咨询，再见！祝您生活愉快！",
        "default": "抱歉，我没有理解您的意思。您可以尝试重新描述您的问题，或者联系人工客服。",
    }

# ==================== 上下文記憶管理 ====================

class UserContext:
    """用戶對話上下文"""
    
    def __init__(self, user_id: str):
        self.user_id = user_id
        self.state = DialogState.WELCOME
        self.last_intent = None
        self.entities = {}  # 提取的實體資訊
        self.history = []   # 對話歷史
        self.response_count = 0  # 回應計數器
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
        
    def add_message(self, role: str, content: str):
        """添加對話記錄"""
        self.history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        self.updated_at = datetime.now()
        
    def to_dict(self):
        """轉換為字典"""
        return {
            "user_id": self.user_id,
            "state": self.state.value,
            "last_intent": self.last_intent,
            "entities": self.entities,
            "history_count": len(self.history),
            "response_count": self.response_count,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }

class ContextManager:
    """上下文管理器"""
    
    def __init__(self):
        self.contexts: Dict[str, UserContext] = {}
        
    def get_context(self, user_id: str) -> UserContext:
        """獲取或用戶上下文"""
        if user_id not in self.contexts:
            self.contexts[user_id] = UserContext(user_id)
        return self.contexts[user_id]
    
    def update_state(self, user_id: str, new_state: DialogState):
        """更新用戶狀態"""
        context = self.get_context(user_id)
        context.state = new_state
        context.updated_at = datetime.now()
        
    def save_to_file(self, filename: str = "context_backup.json"):
        """保存上下文到文件"""
        data = {uid: ctx.to_dict() for uid, ctx in self.contexts.items()}
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        logger.info(f"已保存 {len(data)} 個用戶上下文到 {filename}")

# ==================== 正則匹配引擎 ====================

class RegexMatcher:
    """正則表達式匹配引擎"""
    
    def __init__(self):
        self.patterns = RegexPatterns()
        
    def match_intent(self, text: str) -> Tuple[Optional[str], Optional[str]]:
        """
        匹配用戶意圖
        返回: (意圖類型, 具體意圖)
        """
        text_lower = text.lower()
        
        # 檢查所有正則模式
        for category_name, category in [
            ("withdrawal", self.patterns.WITHDRAWAL),
            ("deposit", self.patterns.DEPOSIT),
            ("account", self.patterns.ACCOUNT),
            ("general", self.patterns.GENERAL)
        ]:
            for intent_name, pattern in category.items():
                if re.search(pattern, text_lower):
                    logger.info(f"匹配到意圖: {category_name}.{intent_name}")
                    return category_name, intent_name
        
        return None, None

# ==================== 對話狀態機 ====================

class DialogStateMachine:
    """對話狀態機"""
    
    def __init__(self):
        self.context_manager = ContextManager()
        self.regex_matcher = RegexMatcher()
        self.responses = Responses()
        
    def process_message(self, user_id: str, user_message: str) -> str:
        """處理用戶訊息"""
        # 獲取上下文
        context = self.context_manager.get_context(user_id)
        context.add_message("user", user_message)
        
        # 正則匹配意圖
        category, intent = self.regex_matcher.match_intent(user_message)
        context.last_intent = f"{category}.{intent}" if category and intent else None
        
        # 根據當前狀態和意圖選擇回應
        response = self._select_response(context, category, intent)
        
        # 更新狀態
        self._update_state(context, category, intent)
        
        # 記錄機器人回應
        context.add_message("bot", response)
        context.response_count += 1
        
        logger.info(f"用戶 {user_id} 狀態: {context.state.value}, 回應: {response[:50]}...")
        
        return response
    
    def _select_response(self, context: UserContext, category: str, intent: str) -> str:
        """選擇回應"""
        
        # 通用意圖優先
        if category == "general":
            if intent == "greeting":
                return self.responses.GENERAL_RESPONSES["greeting"]
            elif intent == "thanks":
                return self.responses.GENERAL_RESPONSES["thanks"]
            elif intent == "bye":
                return self.responses.GENERAL_RESPONSES["bye"]
        
        # 根據狀態選擇回應
        if context.state == DialogState.WITHDRAWAL_COMPLAINT:
            # 提款抱怨處理
            stage = self._get_withdrawal_stage(context.response_count)
            responses = self.responses.WITHDRAWAL_COMFORT[stage]
            return responses[context.response_count % len(responses)]
            
        elif context.state == DialogState.DEPOSIT_ISSUE:
            # 存款問題處理
            responses = self.responses.DEPOSIT_RESPONSES
            return responses[context.response_count % len(responses)]
            
        elif context.state == DialogState.ACCOUNT_PROBLEM:
            # 帳號問題處理
            responses = self.responses.ACCOUNT_RESPONSES
            return responses[context.response_count % len(responses)]
        
        # 默認回應
        return self.responses.GENERAL_RESPONSES["default"]
    
    def _update_state(self, context: UserContext, category: str, intent: str):
        """更新狀態"""
        
        if category == "withdrawal":
            if intent in ["complaint_slow", "urgent", "angry"]:
                self.context_manager.update_state(context.user_id, DialogState.WITHDRAWAL_COMPLAINT)
            elif intent == "query_status":
                self.context_manager.update_state(context.user_id, DialogState.QUERY_STATUS)
                
        elif category == "deposit":
            self.context_manager.update_state(context.user_id, DialogState.DEPOSIT_ISSUE)
            
        elif category == "account":
            self.context_manager.update_state(context.user_id, DialogState.ACCOUNT_PROBLEM)
    
    def _get_withdrawal_stage(self, response_count: int) -> str:
        """根據回應次數決定提款安慰階段"""
        if response_count < 3:
            return "stage1"
        elif response_count < 6:
            return "stage2"
        else:
            return "stage3"

# ==================== 模擬測試 ====================

def simulate_conversation():
    """模擬對話測試"""
    print("=== TG 機器人模擬測試 ===\n")
    
    bot = DialogStateMachine()
    user_id = "test_user_001"
    
    # 測試對話
    test_messages = [
        "你好",
        "提现怎么久我都不敢再玩了",
        "到底还要等多久啊",
        "急死了，快点行不行",
        "谢谢",
        "再见"
    ]
    
    for msg in test_messages:
        print(f"用戶: {msg}")
        response = bot.process_message(user_id, msg)
        print(f"機器人: {response}\n")
    
    # 顯示上下文
    context = bot.context_manager.get_context(user_id)
    print(f"\n=== 對話上下文 ===")
    print(f"用戶ID: {context.user_id}")
    print(f"當前狀態: {context.state.value}")
    print(f"最後意圖: {context.last_intent}")
    print(f"回應次數: {context.response_count}")
    print(f"對話記錄數: {len(context.history)}")
    
    # 保存上下文
    bot.context_manager.save_to_file("test_context.json")
    print("\n上下文已保存到 test_context.json")

# ==================== 實際TG機器人集成 ====================

"""
# 實際TG機器人代碼（需要安裝 python-telegram-bot）

from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 創建對話狀態機
dialog_bot = DialogStateMachine()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("您好！我是客服助手，有什么可以帮您的吗？")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    user_message = update.message.text
    
    # 處理訊息
    response = dialog_bot.process_message(user_id, user_message)
    
    # 發送回應
    await update.message.reply_text(response)

async def save_context(update: Update, context: ContextTypes.DEFAULT_TYPE):
    dialog_bot.context_manager.save_to_file()
    await update.message.reply_text("上下文已保存！")

def main():
    # 替換為你的Bot Token
    TOKEN = "YOUR_BOT_TOKEN_HERE"
    
    application = Application.builder().token(TOKEN).build()
    
    # 註冊處理器
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("save", save_context))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # 啟動機器人
    application.run_polling()

if __name__ == "__main__":
    main()
"""

# ==================== 主程序 ====================

if __name__ == "__main__":
    # 運行模擬測試
    simulate_conversation()
    
    print("\n=== 如何使用 ===")
    print("1. 安裝依賴: pip install python-telegram-bot")
    print("2. 獲取Bot Token: 通過 @BotFather")
    print("3. 修改代碼中的 TOKEN")
    print("4. 運行: python tg_bot_example.py")
    print("\n=== 正則測試工具 ===")
    print("可以使用 regex101.com 測試和優化正則表達式")
    print("可以使用 ovobot.top 管理關鍵詞和話術")