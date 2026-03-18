# TG 自動化應答機器人 - 完整部署指南

## 🎯 項目目標
創建一個能根據上下文智能回應的TG機器人，使用：
1. **正則表達式**（regex101.com）進行精確匹配
2. **上下文記憶**來理解對話流程
3. **多階段回應**來處理複雜對話

## 📁 檔案結構
```
tg_bot/
├── bot.py                    # 主程式
├── config.py                # 配置檔案
├── regex_patterns.json      # 正則表達式配置
├── responses.json           # 回應話術配置
├── requirements.txt         # 依賴套件
├── user_data/              # 用戶數據存儲
│   ├── user_001.json
│   └── user_002.json
└── logs/                   # 日誌檔案
    └── bot.log
```

## 🔧 安裝步驟

### 1. 環境準備
```bash
# 創建項目目錄
mkdir tg_bot
cd tg_bot

# 創建虛擬環境（可選）
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 2. 安裝依賴
```bash
pip install python-telegram-bot
pip install regex
```

或創建 `requirements.txt`：
```txt
python-telegram-bot==20.3
regex==2023.6.3
```

### 3. 獲取Bot Token
1. 在TG中搜索 `@BotFather`
2. 發送 `/newbot`
3. 按照提示創建機器人
4. 獲取Token（格式：`1234567890:ABCdefGHIjklMNOpqrsTUVwxyz`）

## ⚙️ 配置檔案

### config.py
```python
# Bot配置
BOT_TOKEN = "你的Bot Token"
ADMIN_IDS = [123456789]  # 管理員ID

# 正則配置
REGEX_CONFIG = {
    "case_sensitive": False,
    "timeout": 1.0  # 正則匹配超時時間（秒）
}

# 回應配置
RESPONSE_CONFIG = {
    "max_history": 10,  # 記憶的最大對話數
    "default_response": "抱歉，我沒有理解您的意思。",
    "save_interval": 5   # 每5次對話保存一次
}
```

### regex_patterns.json
```json
{
  "withdrawal": {
    "slow": "(提现|提款|取款).*?(慢|久|等|不敢|不想)",
    "status": "(到账|收到|成功|失败|进度|状态)",
    "urgent": "(急|快点|马上|立刻|现在)"
  },
  "deposit": {
    "not_received": "(存款|充值).*(没到|未到|不到|失败)",
    "how": "(怎么|如何|怎样).*(存款|充值)"
  },
  "account": {
    "forgot": "(忘记|忘了).*(密码|密碼|账号)",
    "login": "(无法|不能|登不).*(登录|登陆)"
  }
}
```

### responses.json
```json
{
  "greeting": "👋 您好！我是客服助手，有什么可以帮您的吗？",
  
  "withdrawal_slow": [
    "⏳ 一般取款时间财务中心处理是3-15分钟...",
    "💖 您的心情客服理解，也会一直为您跟进...",
    "🎮 您好，因为网站游戏火红爆奖..."
  ],
  
  "withdrawal_urgent": [
    "🚨 理解您的急切心情，已经为您加急处理！",
    "⚡ 正在为您催促财务中心，请稍等片刻。"
  ],
  
  "thanks": "🙏 不客气！这是我们应该做的。",
  "bye": "👋 感谢您的咨询，再见！"
}
```

## 🚀 快速啟動

### 1. 創建最小化機器人
```python
# quick_start.py
import os
import re
from telegram import Update
from telegram.ext import Application, MessageHandler, filters

# 簡單正則匹配
PATTERNS = {
    "提款慢": r"(提现|提款).*(慢|久|等)",
    "存款問題": r"(存款|充值).*(没到|未到)",
    "你好": r"(你好|您好|hi|hello)"
}

RESPONSES = {
    "提款慢": "⏳ 提款正在處理中，請耐心等待3-15分鐘。",
    "存款問題": "💳 正在查詢您的存款，請稍候。",
    "你好": "👋 您好！有什麼可以幫您？",
    "default": "❓ 抱歉，我沒有理解您的意思。"
}

async def handle_message(update: Update, context):
    text = update.message.text.lower()
    
    for intent, pattern in PATTERNS.items():
        if re.search(pattern, text):
            await update.message.reply_text(RESPONSES[intent])
            return
    
    await update.message.reply_text(RESPONSES["default"])

# 啟動機器人
app = Application.builder().token("YOUR_TOKEN").build()
app.add_handler(MessageHandler(filters.TEXT, handle_message))
app.run_polling()
```

### 2. 運行測試
```bash
python quick_start.py
```

## 🔍 正則表達式優化（使用 regex101.com）

### 測試正則表達式
1. 訪問 https://regex101.com
2. 在 "Test String" 輸入測試文本
3. 在 "Regular Expression" 輸入正則
4. 查看匹配結果

### 正則範例
```regex
# 匹配提款抱怨（多種變體）
(提现|提款|取款|出款).*?(太|很|非常)?(慢|久|长|长时间|等很久|等不及)

# 匹配金額（提取數字）
(提现|提款).*?(\d+)(元|块|块钱)

# 匹配時間（提取時間詞）
(等|等待).*?(\d+)(分钟|分钟|小时|天)

# 匹配情緒詞
(生气|愤怒|不爽|讨厌|恨).*(提现|提款)
```

## 📊 上下文管理

### 對話狀態設計
```python
class ConversationState:
    def __init__(self, user_id):
        self.user_id = user_id
        self.current_topic = None      # 當前話題
        self.stage = 0                 # 對話階段
        self.entities = {}             # 提取的實體
        self.history = []              # 對話歷史
        self.waiting_for = None        # 等待用戶輸入什麼
        
    def update(self, user_message, bot_response):
        self.history.append({
            "user": user_message,
            "bot": bot_response,
            "time": datetime.now()
        })
        
        # 自動判斷下一階段
        if "提款" in user_message and "慢" in user_message:
            self.current_topic = "withdrawal_slow"
            self.stage += 1
```

### 狀態轉移示例
```
開始
  ↓
用戶: 提款好慢
  ↓
狀態: topic=withdrawal_slow, stage=1
  ↓
回應: 第一階段安慰話術
  ↓
用戶: 到底還要等多久
  ↓
狀態: topic=withdrawal_slow, stage=2
  ↓
回應: 第二階段詳細解釋
```

## 🛠️ 進階功能

### 1. 數據持久化
```python
import json
import sqlite3

# SQLite存儲
class Database:
    def __init__(self):
        self.conn = sqlite3.connect('bot_data.db')
        self.create_tables()
    
    def create_tables(self):
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY,
                user_id TEXT,
                message TEXT,
                response TEXT,
                timestamp DATETIME
            )
        ''')
```

### 2. 管理後台
```python
# Web管理界面
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/admin')
def admin():
    # 顯示統計數據
    return render_template('admin.html')
```

### 3. 數據分析
```python
# 分析對話數據
def analyze_conversations():
    # 最常見問題
    # 回應效果
    # 用戶滿意度
    pass
```

## 🧪 測試策略

### 1. 單元測試
```python
import unittest

class TestRegex(unittest.TestCase):
    def test_withdrawal_slow(self):
        pattern = r"(提现|提款).*(慢|久|等)"
        self.assertTrue(re.search(pattern, "提款好慢"))
        self.assertTrue(re.search(pattern, "提现等很久"))
        self.assertFalse(re.search(pattern, "存款問題"))
```

### 2. 集成測試
```python
# 模擬完整對話
def test_conversation_flow():
    bot = RegexBot()
    
    # 模擬用戶對話
    responses = []
    responses.append(bot.process("你好"))
    responses.append(bot.process("提款好慢"))
    responses.append(bot.process("還要等多久"))
    
    assert len(responses) == 3
    assert "您好" in responses[0]
    assert "耐心" in responses[1]
```

### 3. 壓力測試
```python
# 測試多用戶併發
import threading

def simulate_user(user_id):
    bot = RegexBot()
    for i in range(100):
        bot.process(f"用戶{user_id}訊息{i}")

# 啟動10個模擬用戶
threads = []
for i in range(10):
    t = threading.Thread(target=simulate_user, args=(i,))
    threads.append(t)
    t.start()
```

## 📈 監控和日誌

### 日誌配置
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)
```

### 關鍵指標
```python
# 追蹤機器人性能
METRICS = {
    "messages_processed": 0,
    "response_time_avg": 0,
    "match_rate": 0,  # 正則匹配成功率
    "user_satisfaction": 0  # 用戶滿意度
}
```

## 🚨 故障排除

### 常見問題
1. **Token無效**：重新從 @BotFather 獲取
2. **正則不匹配**：使用 regex101.com 測試
3. **記憶體洩漏**：定期清理舊對話
4. **回應超時**：優化正則表達式

### 調試技巧
```python
# 啟用調試模式
DEBUG = True

def debug_log(message):
    if DEBUG:
        print(f"[DEBUG] {message}")
        
# 在關鍵位置添加日誌
debug_log(f"匹配意圖: {intent}")
debug_log(f"用戶上下文: {context}")
```

## 📚 學習資源

### 正則表達式
- [regex101.com](https://regex101.com) - 在線測試工具
- [Regular Expressions Cookbook](https://www.oreilly.com/library/view/regular-expressions-cookbook/9781449327453/) - 正則食譜

### Telegram Bot
- [python-telegram-bot文檔](https://python-telegram-bot.org/)
- [Telegram Bot API](https://core.telegram.org/bots/api)

### 對話系統
- [Chatbot Design](https://www.designingbots.com/) - 聊天機器人設計
- [Conversational AI](https://www.conversationalai.com/) - 對話式AI

## 🎉 下一步

### 短期目標
1. ✅ 基本正則匹配
2. ✅ 簡單回應
3. ⬜ 上下文記憶
4. ⬜ 數據持久化

### 中期目標
1. ⬜ 管理後台
2. ⬜ 數據分析
3. ⬜ 多語言支持
4. ⬜ 插件系統

### 長期目標
1. ⬜ AI集成（GPT）
2. ⬜ 語音支持
3. ⬜ 多平台支持
4. ⬜ 企業級部署

## 📞 支持

遇到問題時：
1. 檢查日誌檔案 `bot.log`
2. 測試正則表達式在 regex101.com
3. 查看 python-telegram-bot 文檔
4. 在相關社群尋求幫助

---

**開始你的TG機器人開發之旅吧！** 🚀