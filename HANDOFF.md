# Project Handoff

## Last Updated

2026-12-31

## Last Agent

Claude Code (Claude Opus 5.6)

## Current Branch

feature/site-structure

## Current Goal

補齊官方網站的基本頁面，並保留既有作品與網址。

## Completed

- 新增作品、芸術家、読みもの、LemonLabについて、お問い合わせ、404
- 首頁導覽改為全站導覽，內容與「二十一の無」不變
- canonical、Open Graph、sitemap、robots.txt
- 檢查腳本與 AI 協作文件

## In Progress

Pull Request 等待負責人檢查。

## Next Tasks

- 檢查日文文案後合併
- 準備 Open Graph 圖片
- 有完整內容後再建立繁體中文與英文版

## Technical Decisions

- 維持純 HTML。改用 Astro 會需要改 Pages 發布設定，目前頁數不多，不值得
- `sanpitsu/` 完全沒有修改

## Known Issues

- 芸術家頁目前只有準備中的說明
- 首頁導覽不再直接連到 Threads，連結仍在頁尾

## Test Results

- 本機 `scripts/check_site.py` 通過，8 頁。
- Chromium 檢查首頁（390、1280 px）、作品頁、介紹頁與 `/sanpitsu/`，沒有水平溢出或載入錯誤。

## Deployment Status

線上仍是 `main` 的舊版。合併後 GitHub Pages 會自動發布。
