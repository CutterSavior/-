# YCA 話術自動化處理系統

這是一個用於處理客服話術的自動化系統，包含：
1. 話術資料處理腳本
2. TG機器人對話系統
3. 正則表達式匹配引擎

## 📁 目錄結構

```
├── data/                    # 資料檔案
│   ├── yca_input.json      # 原始話術資料 (244條)
│   ├── yca_complete_contain.json    # 完整『訊息包含』模式話術
│   ├── yca_contain_simple_test.json # 簡單測試檔案
│   ├── yca_contain_tiny_test.json   # 極小測試檔案
│   └── yca_correct_format.json      # 正確格式話術
├── scripts/                 # 處理腳本
│   ├── create_complete_contain.py    # 創建完整『訊息包含』模式
│   ├── create_contain_mode.py        # 創建『訊息包含』模式
│   ├── create_correct_format.py      # 創建正確格式
│   ├── create_categorized.py         # 創建分類結構
│   ├── create_minimal.py             # 創建最小化版本
│   ├── create_smaller_batches.py     # 創建小批次
│   ├── create_ultra_compressed.py    # 創建極度壓縮版本
│   ├── create_ultra_minimal.py       # 創建極簡版本
│   ├── fix_keywords.py               # 修正關鍵詞
│   ├── optimize_with_regex.py        # 使用正則優化
│   ├── simple_fix.py                 # 簡單修正
│   ├── simple_tg_bot.py              # 簡單TG機器人
│   ├── split_correct_format.py       # 分割正確格式
│   ├── split_into_batches.py         # 分割批次
│   └── tg_bot_example.py             # TG機器人範例
├── docs/                    # 文檔
│   ├── tg_bot_architecture.md       # TG機器人架構
│   └── DEPLOY_GUIDE.md              # 部署指南
└── README.md               # 本文件
```

## 🎯 核心功能

### 1. 話術處理
- **關鍵詞分析**：自動分析話術內容，推測會員會問什麼
- **格式轉換**：轉換為可匯入的JSON格式
- **分類管理**：按分類組織話術
- **批次處理**：支援分批匯入

### 2. TG機器人系統
- **正則匹配**：使用正則表達式精確匹配用戶輸入
- **上下文記憶**：記住對話狀態和歷史
- **多階段回應**：根據對話階段提供不同回應
- **狀態管理**：完整的對話狀態機

### 3. 正則表達式引擎
- **多模式匹配**：支援多種正則模式
- **意圖識別**：自動識別用戶意圖
- **實體提取**：提取金額、時間等實體資訊

## 🚀 快速開始

### 1. 處理話術資料
```bash
# 進入腳本目錄
cd scripts

# 創建『訊息包含』模式話術
python create_complete_contain.py

# 創建正確格式話術
python create_correct_format.py
```

### 2. 運行TG機器人測試
```bash
# 運行簡單測試
python simple_tg_bot.py

# 運行完整範例
python tg_bot_example.py
```

### 3. 部署TG機器人
1. 從 @BotFather 獲取Bot Token
2. 修改腳本中的 `TOKEN` 變數
3. 運行機器人

## 📊 資料檔案說明

### yca_input.json
- **來源**：原始話術資料
- **數量**：244條話術
- **格式**：包含分類、標題、答案
- **用途**：所有處理的基礎資料

### yca_complete_contain.json
- **模式**：『訊息包含』模式
- **特點**：`is_regex_model: false`, `is_ignore_case: true`
- **匹配邏輯**：用戶輸入包含任一關鍵詞即觸發
- **回應格式**：多段式 `<code>` 包裝

### yca_correct_format.json
- **格式**：完全符合系統要求的格式
- **欄位**：正確的snake_case欄位名稱
- **HTML**：正確的 `<pre class="ql-syntax">` 格式
- **設定**：根據內容自動調整布林值設定

## 🔧 技術細節

### 正則表達式匹配
系統使用正則表達式進行智能匹配，支援：
- **精確匹配**：`(提现|提款|取款).*(慢|久|等)`
- **模糊匹配**：`.*(存款|充值).*(没到|未到)`
- **情緒識別**：`(生气|愤怒|不爽).*(提现|提款)`

### 對話狀態管理
```python
# 狀態轉移示例
用戶: "提现怎么久我都不敢再玩了"
  → 匹配: "withdrawal_slow"
  → 狀態: "WITHDRAWAL_COMPLAINT"
  → 回應: 第一階段安慰話術
```

### 上下文記憶
- **用戶ID**：唯一識別用戶
- **當前話題**：正在處理的問題類型
- **對話階段**：第幾次回應
- **歷史記錄**：完整的對話歷史

## 🛠️ 工具整合

### regex101.com
用於測試和優化正則表達式：
1. 在 "Test String" 輸入測試文本
2. 在 "Regular Expression" 輸入正則
3. 查看匹配結果並優化

### ovobot.top
用於管理關鍵詞和話術：
1. 管理正則模式
2. 管理回應話術
3. 分析對話數據

## 📈 進階功能

### 1. 數據持久化
- SQLite數據庫存儲
- JSON檔案備份
- 定期自動保存

### 2. 管理後台
- Web管理界面
- 數據統計分析
- 話術管理工具

### 3. 監控日誌
- 詳細對話日誌
- 性能指標監控
- 錯誤追蹤

## 🧪 測試策略

### 單元測試
```python
# 測試正則匹配
def test_withdrawal_slow():
    pattern = r"(提现|提款).*(慢|久|等)"
    assert re.search(pattern, "提款好慢")
    assert re.search(pattern, "提现等很久")
```

### 集成測試
```python
# 測試完整對話流程
def test_conversation_flow():
    bot = RegexBot()
    responses = []
    responses.append(bot.process("你好"))
    responses.append(bot.process("提款好慢"))
    assert len(responses) == 2
```

### 壓力測試
```python
# 測試多用戶併發
def simulate_multiple_users():
    # 模擬10個用戶同時對話
    pass
```

## 📞 支持

遇到問題時：
1. 檢查日誌檔案
2. 測試正則表達式在 regex101.com
3. 查看文檔中的常見問題
4. 在GitHub提交Issue

## 📄 許可證

MIT License

## 🙏 致謝

感謝使用本系統！如果有任何問題或建議，請隨時聯繫。

---

**開始你的自動化客服之旅吧！** 🚀