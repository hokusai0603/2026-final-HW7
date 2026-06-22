# 專案開發紀錄 (Project Development Record)

## 專案簡介 (Project Overview)
**專案名稱:** 沉浸式 RPG NPC 與資產生成引擎 (AI NPC & Asset Forge)

**核心功能:** 針對獨立遊戲開發者設計。使用者輸入簡短的世界觀與角色定位（例如：「賽博龐克世界的黑市商人」），系統自動生成該 NPC 的完整背景故事、對話樹（Dialogue Tree），以及風格一致的角色立繪。

**技術堆疊:**
- **LLM:** 使用 API (如 Big Pickle) 進行 Prompt Engineering，負責擴寫角色設定，並將其轉換為標準化的 JSON 格式以供遊戲引擎讀取，同時自動生成給繪圖模型的精準 Prompt。
- **Diffusion:** 部署 Stable Diffusion，並結合 ControlNet (OpenPose) 鎖定角色的特定姿勢（如：站立、施法），搭配特定遊戲美術風格的 LoRA，確保生成的資產可以直接應用於遊戲中。

## 開發日誌 (Development Log)

### [2026-06-22]
**關鍵 Prompt:**
"沉浸式 RPG NPC 與資產生成引擎...這是起點，請閱讀並且理解"

**使用的工具組合:**
- `write_to_file`: 更新 `record.md` 紀錄專案資訊，並建立 `implementation_plan.md` 以進行專案規劃。

**Agent 協助解決之技術問題:**
- 梳理使用者需求，將核心功能與技術堆疊整理進入 `record.md`。
- 進入 Planning Mode，撰寫系統開發架構草案與實作計畫 (`implementation_plan.md`)，準備與使用者進行初步架構的對齊。

### [2026-06-22] (後續更新)
**關鍵 Prompt:**
"幫我新增可以進行 stable diffusion 的生成模型，如果可能的話，請利用ollama的模型趣進行。請幫我紀錄這一段對話"

**使用的工具組合:**
- `replace_file_content`: 更新 `record.md`，記錄最新的對話與需求。
- `write_to_file`: 建立新的 `implementation_plan.md` 來規劃 Image Generation (圖片生成) 的實作方式，並向使用者釐清 Ollama 的技術限制。

**Agent 協助解決之技術問題:**
- 解釋 Ollama 框架的限制 (僅支援純文字與視覺問答模型，不支援 Text-to-Image 圖片生成)。
- 規劃後端串接 Stable Diffusion 本地 API 的架構，並建立實作計畫供使用者確認。

### [2026-06-22] (後續更新 - 選定方案)
**關鍵 Prompt:**
"幫我選擇huggingface api，並且同時紀錄此次對話"

**使用的工具組合:**
- `replace_file_content`: 更新 `record.md`，記錄使用者的方案選擇。
- `replace_file_content`: 更新 `task.md`，新增串接 Hugging Face API 的任務。
- `replace_file_content`: 修改 `backend/main.py`，加入呼叫 Hugging Face Inference API 的非同步生成邏輯。

**Agent 協助解決之技術問題:**
- 協助開發者選擇適合的輕量級解法 (HF API)，並自動修改 FastAPI 伺服器程式碼，實現從 Ollama 產生的 Prompt 直接呼叫遠端模型進行繪圖，並回傳 Base64 圖片給前端。

### [2026-06-22] (最終架構調整)
**關鍵 Prompt:**
"我就算使用私人的手機網路也連不上，請幫我檢查accessibility"、"既然現在沒有使用到hugging face的話，請幫我修正專案內容，以及readme 以及紀錄這段對話"

**使用的工具組合:**
- `run_command`: 在使用者本機端執行 `nslookup` 與 `ping` 進行網路除錯。
- `multi_replace_file_content`: 將 `backend/main.py` 中的 Hugging Face API 完全移除，更名並替換為 `generate_image_pollinations` 邏輯。
- `replace_file_content`: 更新 `README.md`，將圖像生成的說明改為 Pollinations.ai。
- `replace_file_content`: 更新 `record.md` 記錄本次決策。

**Agent 協助解決之技術問題:**
- 透過網路指令診斷出底層 DNS 解析失敗 (getaddrinfo failed)。
- 果斷將圖片生成 API 從受阻擋的 Hugging Face 切換至無須 Token、更穩定的開源方案 Pollinations.ai，同時清理無用的 Token 變數與函式，並更新專題說明文件確保最終繳交品質。
