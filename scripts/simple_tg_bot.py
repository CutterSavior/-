#!/usr/bin/env python3
"""
簡單TG機器人 - 快速入門版
使用正則表達式匹配 + 上下文記憶
"""

import re
import json
from datetime import datetime

# ==================== 1. 正則表達式配置 ====================
# 可以在 regex101.com 測試和優化這些正則

REGEX_PATTERNS = {
    # 提款抱怨
    "withdrawal_slow": r"(提现|提款|取款).*?(慢|久|等|不敢|不想|太慢|很久)",
    "withdrawal_status": r"(到账|收到|成功|失败|进度|状态|好了吗|到了吗)",
    "withdrawal_urgent": r"(急|快点|马上|立刻|现在|立刻马上)",
    
    # 存款問題
    "deposit_not_received": r"(存款|充值).*(没到|未到|不到|失败)",
    "deposit_how": r"(怎么|如何|怎样).*(存款|充值)",
    
    # 帳號問題
    "account_forgot": r"(忘记|忘了).*(密码|密碼|账号|帐号)",
    "account_cant_login": r"(无法|不能|登不).*(登录|登陆)",
    
    # 通用
    "greeting": r"(你好|您好|嗨|hello|hi)",
    "thanks": r"(谢谢|感謝|thank you)",
    "bye": r"(再见|拜拜|bye|退出)",
}

# ==================== 2. 回應話術配置 ====================
# 可以在 ovobot.top 管理這些話術

RESPONSES = {
    "greeting": "👋 您好！我是客服助手，有什么可以帮您的吗？",
    
    "withdrawal_slow": [
        "⏳ 一般取款时间财务中心处理是3-15分钟，财务中心正在依序处理中，请您耐心等待一下。",
        "💖 您的心情客服理解，也会一直为您跟进您的款项，目前网站财务中心确实正在依序处理您的款项。",
        "🎮 您好，因为网站游戏火红爆奖，出款人数较多，财务中心目前正在依序处理，还请您耐心等待一下。",
    ],
    
    "withdrawal_status": [
        "🔍 正在为您查询提款状态，请稍候...",
        "📊 查询到您的提款正在处理中，由于取款是系统自动审核，需要一定的时间。",
        "✅ 您的提款已处理成功，请查收您的银行卡。",
    ],
    
    "withdrawal_urgent": [
        "🚨 理解您的急切心情，已经为您加急处理！",
        "⚡ 正在为您催促财务中心，请稍等片刻。",
        "🔝 已将您的提款订单标记为优先处理。",
    ],
    
    "deposit_not_received": [
        "💳 正在为您查询此笔存款问题，请稍候。",
        "🔄 查询到您的存款正在处理中，由于是系统自动审核，需要一定的时间。",
        "📥 您好，您的存款订单已提交成功，财务中心正在依序处理中。",
    ],
    
    "account_forgot": [
        "🔑 若您忘记密码，请提供您的会员账号，我们将为您重置密码。",
        "📝 为了能更好地为您提供服务，请您提供您的【会员帐号】或【ID】。",
    ],
    
    "thanks": "🙏 不客气！这是我们应该做的，祝您游戏愉快！",
    "bye": "👋 感谢您的咨询，再见！祝您生活愉快！",
    
    "default": "❓ 抱歉，我没有理解您的意思。您可以尝试重新描述您的问题。",
}

# ==================== 3. 上下文記憶 ====================

class UserMemory:
    """用戶對話記憶"""
    
    def __init__(self, user_id):
        self.user_id = user_id
        self.conversation = []  # 對話記錄
        self.last_topic = None  # 最後話題
        self.response_count = 0  # 回應次數
        self.created_at = datetime.now()
        
    def add_message(self, role, text):
        """添加對話記錄"""
        self.conversation.append({
            "time": datetime.now().isoformat(),
            "role": role,
            "text": text
        })
        
    def get_last_n_messages(self, n=5):
        """獲取最近n條對話"""
        return self.conversation[-n:] if len(self.conversation) >= n else self.conversation
        
    def save(self):
        """保存到文件"""
        filename = f"user_{self.user_id}.json"
        data = {
            "user_id": self.user_id,
            "last_topic": self.last_topic,
            "response_count": self.response_count,
            "created_at": self.created_at.isoformat(),
            "conversation": self.conversation
        }
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"💾 已保存用戶 {self.user_id} 的對話記錄到 {filename}")

# ==================== 4. 正則匹配引擎 ====================

class RegexBot:
    """正則匹配機器人"""
    
    def __init__(self):
        self.user_memories = {}  # user_id -> UserMemory
        
    def get_memory(self, user_id):
        """獲取用戶記憶"""
        if user_id not in self.user_memories:
            self.user_memories[user_id] = UserMemory(user_id)
        return self.user_memories[user_id]
    
    def match_intent(self, text):
        """使用正則匹配意圖"""
        text_lower = text.lower()
        
        for intent, pattern in REGEX_PATTERNS.items():
            if re.search(pattern, text_lower):
                print(f"🔍 匹配到意圖: {intent} (正則: {pattern})")
                return intent
                
        return None
    
    def get_response(self, intent, user_memory):
        """獲取回應"""
        if intent in RESPONSES:
            responses = RESPONSES[intent]
            
            # 如果是列表，根據回應次數選擇
            if isinstance(responses, list):
                index = user_memory.response_count % len(responses)
                return responses[index]
            else:
                return responses
                
        return RESPONSES["default"]
    
    def process_message(self, user_id, user_message):
        """處理用戶訊息"""
        print(f"\n=== 處理訊息 ===")
        print(f"用戶 {user_id}: {user_message}")
        
        # 獲取用戶記憶
        memory = self.get_memory(user_id)
        memory.add_message("user", user_message)
        
        # 正則匹配意圖
        intent = self.match_intent(user_message)
        memory.last_topic = intent
        
        # 獲取回應
        response = self.get_response(intent, memory)
        memory.add_message("bot", response)
        memory.response_count += 1
        
        print(f"機器人回應: {response}")
        
        # 自動保存（每5次對話保存一次）
        if memory.response_count % 5 == 0:
            memory.save()
            
        return response

# ==================== 5. 模擬對話測試 ====================

def test_bot():
    """測試機器人"""
    print("🤖 TG 機器人測試開始\n")
    
    bot = RegexBot()
    user_id = "test_user_001"
    
    # 測試對話
    test_cases = [
        "你好",
        "提现怎么久我都不敢再玩了",
        "到底还要等多久啊",
        "急死了，快点行不行",
        "我的存款还没到",
        "忘记密码怎么办",
        "谢谢",
        "再见"
    ]
    
    for message in test_cases:
        print(f"\n用戶: {message}")
        response = bot.process_message(user_id, message)
        print(f"機器人: {response}")
    
    # 顯示統計
    memory = bot.get_memory(user_id)
    print(f"\n📊 對話統計:")
    print(f"  用戶ID: {memory.user_id}")
    print(f"  總對話數: {len(memory.conversation)}")
    print(f"  回應次數: {memory.response_count}")
    print(f"  最後話題: {memory.last_topic}")
    
    # 保存最終記錄
    memory.save()

# ==================== 6. 實際TG機器人集成 ====================

"""
# 實際TG機器人代碼（取消註釋並修改TOKEN）

import asyncio
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# 創建機器人實例
regex_bot = RegexBot()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 您好！我是客服助手，有什么可以帮您的吗？")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    user_message = update.message.text
    
    # 處理訊息
    response = regex_bot.process_message(user_id, user_message)
    
    # 發送回應
    await update.message.reply_text(response)

async def save_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    memory = regex_bot.get_memory(user_id)
    memory.save()
    await update.message.reply_text("💾 您的對話記錄已保存！")

async def stats_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = str(update.effective_user.id)
    memory = regex_bot.get_memory(user_id)
    
    stats_text = f"""
📊 您的對話統計:
• 總對話數: {len(memory.conversation)}
• 回應次數: {memory.response_count}
• 最後話題: {memory.last_topic or '無'}
• 開始時間: {memory.created_at.strftime('%Y-%m-%d %H:%M')}
    """
    
    await update.message.reply_text(stats_text)

def main():
    # 🔑 替換為你的Bot Token（從 @BotFather 獲取）
    TOKEN = "YOUR_BOT_TOKEN_HERE"
    
    # 創建應用
    application = Application.builder().token(TOKEN).build()
    
    # 註冊命令
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("save", save_command))
    application.add_handler(CommandHandler("stats", stats_command))
    
    # 註冊訊息處理器
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # 啟動機器人
    print("🤖 機器人啟動中...")
    application.run_polling()

if __name__ == "__main__":
    main()
"""

# ==================== 主程序 ====================

if __name__ == "__main__":
    # 運行測試
    test_bot()
    
    print("\n" + "="*50)
    print("🎯 如何部署真正的TG機器人:")
    print("1. 安裝依賴: pip install python-telegram-bot")
    print("2. 通過 @BotFather 創建機器人，獲取Token")
    print("3. 修改代碼中的 TOKEN = 'YOUR_BOT_TOKEN_HERE'")
    print("4. 取消註釋最後的 main() 部分")
    print("5. 運行: python simple_tg_bot.py")
    print("\n🔧 工具推薦:")
    print("• regex101.com - 測試和優化正則表達式")
    print("• ovobot.top - 管理關鍵詞和話術")
    print("\n💡 進階功能:")
    print("• 添加數據庫存儲（SQLite/Redis）")
    print("• 添加管理後台")
    print("• 添加數據分析")
    print("• 添加多語言支持")