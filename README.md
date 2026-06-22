# AI NPC & Asset Forge
**沉浸式 RPG NPC 與資產生成引擎**

針對獨立遊戲開發者設計，整合本機端 Ollama (LLM) 提供全自動的角色設定與對話樹生成，搭配極具質感的 Web 介面。

## 系統架構

本專案採用前後端分離架構：
- **前端 (Frontend)**: 使用 Vite + Vanilla JS/HTML/CSS 打造，具備 Cyberpunk 風格與發光特效。負責接收使用者輸入，並向後端請求生成結果，動態渲染 JSON 格式的對話樹與圖像佔位圖。
- **後端 (Backend)**: 使用 Python FastAPI 開發，負責提供 `/api/generate` 接口。核心邏輯透過 API (`http://localhost:11434/api/generate`) 呼叫本機的 **Ollama (qwen2.5:14b)** 進行 Prompt Engineering，並解析回傳的結構化資料。
- **圖像生成**: 介接免費開源的 **Pollinations.ai** API，根據 Ollama 生成的 prompt 動態產出精美角色立繪。

## 如何在本地端執行

請確保您的電腦已安裝:
- Python 3.9+
- Node.js 18+
- Ollama (並已下載 `qwen2.5:14b` 模型，確認背景正在執行)

### 1. 啟動後端服務
開啟終端機，進入 `backend` 資料夾：
```bash
cd backend
# 啟動虛擬環境 (Windows)
.\venv\Scripts\activate
# 若尚未安裝套件，請執行 pip install -r requirements.txt
# 啟動 FastAPI 伺服器
uvicorn main:app --reload
```
伺服器將運行於 `http://localhost:8000`。

### 2. 啟動前端介面
開啟另一個新的終端機，進入 `frontend` 資料夾：
```bash
cd frontend
# 啟動 Vite 開發伺服器
npm run dev
```
終端機會顯示一個本地網址 (例如 `http://localhost:5173`)，請用瀏覽器開啟該網址。

### 3. 開始使用
- 在網頁中輸入「世界觀設定」(World Setting) 與「角色定位」(Character Role)。
- 點擊 `INITIALIZE_GENERATION`。
- 等待後端 Ollama 生成內容，結果將會顯示在下方的 `SYSTEM.OUTPUT` 區塊，包含：姓名、背景、給予 SD 的繪圖 Prompt，以及結構化的對話樹 (Dialogue Tree)。
