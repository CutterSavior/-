import json
import re

# 讀取檔案內容
with open('new_yca_input.json', 'r', encoding='utf-8') as f:
    content = f.read()

# 修復 JSON 中的雙引號問題
# 將話術答案中的雙引號轉義
def fix_quotes(match):
    text = match.group(1)
    # 轉義內部的雙引號
    text = text.replace('"', '\\"')
    return f'"{text}"'

# 修復話術答案欄位
pattern = r'"话术答案": "([^"]*(?:"[^"]*)*)"'
fixed_content = re.sub(pattern, lambda m: f'"话术答案": "{m.group(1).replace(\"\"\", \"\\\\\"\")}"', content)

# 寫回檔案
with open('new_yca_input_fixed.json', 'w', encoding='utf-8') as f:
    f.write(fixed_content)

print('JSON 檔案已修復')

# 測試讀取
try:
    with open('new_yca_input_fixed.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(f'成功讀取 {len(data)} 條記錄')
except json.JSONDecodeError as e:
    print(f'讀取失敗: {e}')