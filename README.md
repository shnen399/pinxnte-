# PIXNET Auto Poster v3

## 部署至 Render
1. Fork 本專案至你的 GitHub
2. 前往 Render，建立新的 Web Service
3. Render 會自動讀取 render.yaml 並完成部署

## 環境變數
- PIXNET_ACCOUNTS: 帳號與密碼，格式為 email1:pass1,email2:pass2

## 本地運行
1. 安裝依賴
```
pip install -r requirements.txt
```
2. 設定環境變數 PIXNET_ACCOUNTS
3. 啟動服務
```
uvicorn main:app --host 0.0.0.0 --port 8000
```