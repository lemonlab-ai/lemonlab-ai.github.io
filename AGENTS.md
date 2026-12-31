# AGENTS.md

用繁體中文與使用者溝通。

## Project Overview

LemonLab 官方網站，網址 https://lemonlab-ai.github.io/ 。日文為主。

## Brand Positioning

LemonLab.ai 是 Dr.Lemon 的文創科技實驗室，融合文化研究、藝術、書法、AI 與互動設計。
風格：極簡、安靜、知性、留白，對日本讀者友善。避免過度商業化與一般 SaaS 樣板。

## Technology Stack

純 HTML、CSS 與少量 JavaScript，沒有建置步驟，也沒有 dependencies。頁面不多，暫時不需要改用 Astro。

## Directory Structure

```text
index.html, study.js   首頁與「二十一の無」
ink/                   首頁使用的字圖
sanpitsu/              三筆，由 Sanpitsu-AI 產生，不要手動修改
projects/ artists/ journal/ about/ contact/
style.css              全站樣式
scripts/check_site.py  連結與 SEO 檢查
```

## Development Commands

```bash
python3 -m http.server 8000      # Windows 用 py -m http.server 8000
python3 scripts/check_site.py    # Windows 用 py scripts/check_site.py
```

## Coding Standards

- 站內連結用相對路徑。`404.html` 例外，必須用 `/` 開頭。
- 新增頁面時，同步更新各頁導覽、canonical 與 `sitemap.xml`。
- 不加入追蹤或分析程式。

## Design Guidelines

沿用現有的紙色、明體與檸檬標誌。日文文字要具體、安靜，不用宣傳口吻。

## Testing Requirements

執行 `scripts/check_site.py`，並用 390 px 與 1280 px 寬度看過。改首頁時，確認 21 個字都能切換。

## Deployment Strategy

GitHub Pages 直接發布 `main` 的根目錄，合併後就會上線。因此一律開 branch 與 Pull Request，由負責人合併。遷移規劃見 `docs/cloudflare-migration.md`。

## Security Requirements

- 不提交 API key、token、SSH key、`.env`、私人素材或原始研究資料。
- 不擅自改變 repository 的公開或私人狀態。
- commit 前檢查 `git diff --cached`。
- 這是 **Public** repository，而且所有檔案都能從網站讀到。不要寫入內部網址、私人專案、未公開的合作或個人資料。

## Content Ownership

`ink/` 的字圖來自 Cleveland Museum of Art 1963.102（CC0）。`sanpitsu/` 程式為 AGPL-3.0，字形依 Arphic Public License。隨筆原文在 note。藝術家內容須經本人確認才能放上。

## Current Constraints

- 不得移動或刪除 `/`、`/#letters`、`/#essay` 與 `/sanpitsu/`。
- 繁體中文與英文預留 `/zh-tw/`、`/en/`，有完整內容才建立。
- 不在這裡建立電商或交易功能。

## Cross-Agent Handoff Rules

1. 開始前讀 `HANDOFF.md`，並核對 `git status -sb`、`git log -3` 與遠端。內容不一致時以程式碼為準。
2. 保留其他人或工具未提交的修改，不要混進自己的 commit。
3. 每完成一個階段就更新 `HANDOFF.md`。只寫真的做過、測過的事；沒跑的測試就寫沒跑。
4. 分支用 `feature/*`、`fix/*`、`docs/*`、`refactor/*`，commit 用 Conventional Commits。禁止 force push。
