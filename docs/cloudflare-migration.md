# 從 GitHub Pages 遷移到 Cloudflare Pages

狀態：只有規劃，尚未執行。Cloudflare 的限制與畫面會改變，動手前請再查官方文件。

## 現在就相容的部分

- 網站是純靜態檔案，沒有 GitHub 專屬功能。
- `404.html` 可以直接沿用。
- Cloudflare Pages 的單一檔案上限是 25 MiB。最大的 `sanpitsu/index.html` 約 16 MB，仍在範圍內。

## 步驟

1. 建立 LemonLab.ai 專用的 Cloudflare 帳號，開啟兩步驟驗證。
2. 在 Workers & Pages 建立 Pages 專案，連接這個 repository，GitHub App 只授權需要的 repository。
3. 設定：Production branch 為 `main`，Framework preset 為 None，Build command 留空，Output directory 為 `/`。
4. 先在 `*.pages.dev` 檢查首頁 21 個字、`/sanpitsu/`、各子頁與 404。
5. 決定正式網域後，把 canonical、`og:url`、`sitemap.xml`、`robots.txt` 與 `scripts/check_site.py` 的 `ORIGIN` 改成新網域。
6. 加入 Custom Domain，確認 HTTPS 正常。
7. 舊網址先保留。GitHub Pages 無法設定伺服器端 301，可在舊頁放 canonical 與 meta refresh 指向新網址。

Astro 專案改用 `pnpm build`、輸出 `dist`，並設定 `SITE_URL=https://<domain>`、`BASE_PATH=/`。

## 注意

- Preview Deployments 預設任何人有網址就能看。未公開的內容要先用 Cloudflare Access 保護。
- 環境變數分成 Production 與 Preview。機密值用加密的 secret，不放進前端。
- 需要表單、大型圖片或資料時，才分別評估 Workers、R2 與 D1。
- 出問題時，把網域指回原本的主機。確認穩定前，不要關閉 GitHub Pages。
