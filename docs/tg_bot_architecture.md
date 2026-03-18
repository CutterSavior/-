# TG 自動化應答機器人架構

## 核心需求
1. **上下文感知**：知道對話進行到哪個階段
2. **正則匹配**：使用正則表達式精確匹配用戶輸入
3. **流程管理**：引導用戶完成完整對話流程
4. **狀態記憶**：記住用戶的選擇和輸入

## 系統架構

### 1. 對話狀態定義
```python
class DialogState:
    def __init__(self):
        self.current_stage = "welcome"  # 當前階段
        self.user_data = {}  # 用戶資料
        self.history = []    # 對話歷史
        self.context = {}    # 上下文資訊
```

### 2. 正則匹配規則（使用 regex101.com 風格）
```python
# 提款相關正則
WITHDRAWAL_PATTERNS = {
    "complaint_slow": r"(提现|提款|取款).*(慢|久|等|不敢|不想)",
    "query_status": r"(到账|收到|成功|失败|进度|状态)",
    "urgent": r"(急|快点|马上|立刻|现在|立刻)",
    "angry": r"(骗|假|垃圾|烂|差|投诉|举报)"
}

# 存款相關正則
DEPOSIT_PATTERNS = {
    "not_received": r"(存款|充值).*(没到|未到|不到|失败)",
    "how_to": r"(怎么|如何|怎样).*(存款|充值)",
    "time": r"(多久|时间|分钟|小时).*(到账)"
}
```

### 3. 對話流程設計

#### 提款抱怨處理流程：
```
用戶輸入 → 正則匹配 → 狀態判斷 → 回應選擇 → 狀態更新
```

**具體流程：**
```
開始
  ↓
用戶：提现怎么久我都不敢再玩了
  ↓
正則匹配：匹配到 "complaint_slow"
  ↓
狀態：進入 "withdrawal_complaint" 階段
  ↓
回應：發送第一階段安慰話術
  ↓
等待用戶回應...
  ↓
如果用戶繼續抱怨 → 發送第二階段話術
如果用戶詢問進度 → 查詢並回報
如果用戶罵人 → 安撫並升級處理
```

### 4. 實現方案

#### 方案A：使用現有框架
```python
# 使用 python-telegram-bot 或 aiogram
# 搭配正則匹配和狀態管理

from telegram.ext import (
    Application, 
    CommandHandler, 
    MessageHandler, 
    filters,
    ConversationHandler
)

# 定義對話狀態
WELCOME, COMPLAINT, QUERY, RESOLVE = range(4)

# 正則匹配處理器
async def handle_message(update, context):
    user_text = update.message.text
    
    # 使用正則匹配
    if re.search(r"提现.*慢|提款.*久", user_text):
        # 進入抱怨處理流程
        await update.message.reply_text("第一階段安慰話術...")
        return COMPLAINT
        
    elif re.search(r"到账|收到", user_text):
        # 查詢狀態
        await update.message.reply_text("正在為您查詢...")
        return QUERY
```

#### 方案B：自建狀態機
```python
class ConversationManager:
    def __init__(self):
        self.states = {
            "welcome": self.handle_welcome,
            "withdrawal_complaint": self.handle_withdrawal_complaint,
            "deposit_issue": self.handle_deposit_issue,
            "account_problem": self.handle_account_problem
        }
        self.current_state = "welcome"
        self.user_context = {}
    
    async def process_message(self, user_message):
        # 1. 正則匹配
        matched_pattern = self.regex_match(user_message)
        
        # 2. 狀態轉移
        next_state = self.get_next_state(self.current_state, matched_pattern)
        
        # 3. 執行狀態處理
        response = await self.states[next_state](user_message)
        
        # 4. 更新狀態
        self.current_state = next_state
        
        return response
```

### 5. 正則表達式設計（regex101.com）

#### 範例正則：
```regex
# 匹配提款抱怨（多種變體）
(提现|提款|取款|出款).*?(太|很|非常)?(慢|久|长|长时间|等很久|等不及)

# 匹配緊急情況
(急|紧急|快点|马上|立刻|现在就要).*(提现|提款|取款)

# 匹配查詢進度
(我的|这笔|这个).*(提现|提款).*(好了吗|到了吗|成功了吗|状态如何)

# 匹配情緒化表達
(骗人|骗子|垃圾|烂网站|差劲|再也不玩|投诉|举报).*(提现|提款)
```

### 6. 上下文記憶設計

```python
class ContextMemory:
    def __init__(self):
        self.conversations = {}  # user_id -> conversation_data
    
    def get_context(self, user_id):
        """獲取用戶對話上下文"""
        if user_id not in self.conversations:
            self.conversations[user_id] = {
                "state": "welcome",
                "last_intent": None,
                "entities": {},  # 提取的實體（金額、時間等）
                "history": [],   # 對話歷史
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            }
        return self.conversations[user_id]
    
    def update_context(self, user_id, updates):
        """更新上下文"""
        context = self.get_context(user_id)
        context.update(updates)
        context["updated_at"] = datetime.now()
```

### 7. 回應策略

#### 分層回應策略：
1. **第一層**：正則精確匹配 → 直接回應
2. **第二層**：意圖識別 → 流程引導
3. **第三層**：上下文匹配 → 繼續對話
4. **第四層**：默認回應 → 轉人工或提供選項

#### 回應選擇邏輯：
```python
def select_response(user_message, context):
    # 1. 正則精確匹配
    for pattern, response in EXACT_PATTERNS.items():
        if re.search(pattern, user_message):
            return response
    
    # 2. 根據上下文選擇
    if context["state"] == "withdrawal_complaint":
        if "angry" in context["last_intent"]:
            return CALM_DOWN_RESPONSES[context["response_count"] % len(CALM_DOWN_RESPONSES)]
        else:
            return COMFORT_RESPONSES[context["response_count"] % len(COMFORT_RESPONSES)]
    
    # 3. 默認回應
    return DEFAULT_RESPONSES[random.randint(0, len(DEFAULT_RESPONSES)-1)]
```

### 8. 部署方案

#### 使用 Docker 部署：
```dockerfile
FROM python:3.9

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["python", "bot.py"]
```

#### 需要的依賴：
```txt
python-telegram-bot==20.3
redis==4.5.4  # 用於狀態存儲
regex==2023.6.3  # 高級正則支持
```

### 9. 測試流程

1. **單元測試**：測試正則匹配
2. **集成測試**：測試對話流程
3. **壓力測試**：測試多用戶併發
4. **回歸測試**：確保修改不破壞現有功能

### 10. 監控和日誌

```python
import logging

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# 記錄對話
def log_conversation(user_id, user_message, bot_response, state):
    logging.info(f"User {user_id}: {user_message}")
    logging.info(f"Bot ({state}): {bot_response}")
```

## 下一步行動

1. **先建立最小可行產品**：
   - 基本正則匹配
   - 簡單狀態管理
   - 基礎回應

2. **逐步擴展**：
   - 添加更多正則模式
   - 完善狀態機
   - 增加上下文記憶

3. **優化**：
   - 使用 Redis 存儲狀態
   - 添加緩存機制
   - 優化正則性能

你需要我幫你：
1. 寫具體的程式碼實現？
2. 設計更詳細的正則模式？
3. 創建測試案例？
4. 還是其他什麼？