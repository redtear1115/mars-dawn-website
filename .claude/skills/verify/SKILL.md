---
name: verify
description: 驗證 mars-dawn-website 的 PR（網站建置、多語連結與文案檢查、390px／1280px 截圖走查、反向檢查、CI）時用。結論照 pr-verify skill 寫。不用於驗證自己寫的 PR、寫功能或文案、部署。
---

# 官網驗證步驟

指令以 [site.yml](../../../.github/workflows/site.yml) 的 `check` job 為準，兩邊不同就照 workflow，並更新這裡。本檔寫法是在 2026-12-25 對照當時的 main 實跑的。

## 0. 開工前

- 驗證者不是作者。記下 PR 的完整 head SHA，結論只對這個 SHA；SHA 變了就重來。
- 在自己的 detached worktree 驗，`git status --porcelain` 要是空的。指令都在 repo 根目錄跑。
- 需要 `python3`、`node`；有幾支檢查會連 GitHub 讀 kit 的公開原始碼。不用 `npm install`，也不用 Xcode。
- 這個 repo 在 Mini 就能驗完：不用貼 `needs-mba-test`，不用發【測試需求】。真的需要實機時，回報派工的人決定，不自己加 label。

## 1. 建置與 CI 同款檢查

Ruff 版本要和 workflow 一樣（先看 `pip install ruff==` 那行）：

```bash
python3 -m venv /tmp/verify-ruff
/tmp/verify-ruff/bin/python -m pip install ruff==0.17.6
```

再跑下面整段。任一行失敗就停在那行。

```bash
PATH="/tmp/verify-ruff/bin:$PATH" bash -euo pipefail <<'EOF'
python3 scripts/lint_ratchet.py --self-test
python3 scripts/lint_ratchet.py
python3 scripts/build_pages.py >/dev/null
test -z "$(git status --porcelain)"   # 重產的頁面要和 commit 一樣
python3 scripts/check_release_versions.py --self-test
python3 scripts/check_release_versions.py
python3 scripts/check_no_inline_scripts.py --self-test
python3 scripts/check_no_inline_scripts.py
python3 scripts/check_theme_link_head.py --self-test
python3 scripts/check_theme_link_head.py
python3 scripts/check_hreflang.py
python3 scripts/check_locales.py
python3 scripts/new_locale.py --check
python3 scripts/check_locales.py --self-test
python3 scripts/check_copy445.py --self-test
python3 scripts/check_copy445.py
python3 scripts/check_links.py
python3 scripts/check_redirects.py --self-test
python3 scripts/check_noindex.py --self-test
python3 scripts/check_noindex.py
python3 scripts/check_store_links.py --self-test
python3 scripts/check_offers.py --self-test
python3 scripts/check_offers.py
python3 scripts/check_price_phase.py --self-test
python3 scripts/check_price_phase.py
python3 scripts/check_invariants.py
python3 scripts/check_app_changelog.py --self-test
python3 scripts/check_cli254.py --self-test
python3 scripts/check_hero.py --kit --self-test
python3 scripts/check_skill.py
python3 scripts/check_error_kinds.py --self-test
python3 scripts/check_legal_render.py --self-test
python3 scripts/check_legal_render.py
python3 scripts/check_theme_index.py --self-test
python3 scripts/check_theme_index.py
python3 scripts/check_theme_kit.py --self-test
python3 scripts/check_theme_kit.py
node scripts/check_theme_sim.mjs
python3 scripts/check_theme_agents.py --self-test
python3 scripts/check_theme_agents.py
python3 scripts/check_workflows.py --self-test
python3 scripts/check_workflows.py
PYTHONDONTWRITEBYTECODE=1 python3 scripts/submission/run_tests.py
python3 scripts/check_theme_gallery.py --self-test
echo ALL-PASSED
EOF
```

- 看到最後的 `ALL-PASSED` 才算全過。
- 和 CI 只差一處：CI 跑 `check_theme_index.py --ci`，它要讀 GitHub 的事件檔，本機會直接失敗。本機不帶 `--ci` 只查目前的樹；和 base 的比對、PR 作者權限只看 CI。
- 不在 CI 裡的 `scripts/check_copy278.py`、`check_copy336.py`、`check_copy363.py`、`check_copy369.py`、`check_copy373.py`、`check_copy383.py`：PR 動到對應票的文案時加跑（`python3 scripts/<檔名>`）。

## 2. 多語連結與文案

- 有哪些語系，看 `python3 scripts/check_locales.py` 印的 `locales served`，不要照舊文件的數字。
- 站內連結：`check_links.py`。hreflang：`check_hreflang.py`。半套語系：`check_locales.py`。三支都在第 1 節。
- `copy_gate`（繁中簡體字與大陸用語）：腳本是 `claim-check` skill 的 `scripts/copy_gate.py`，裝在使用者層級、不在本 repo，需要 `opencc`。只餵這個 PR 新增的繁中行；整頁餵進去會被語言切換裡的簡中誤判。

```bash
git diff -U0 origin/main...HEAD -- 'public/zh-hant/*.md' 'public/zh-hant/*.html' \
  | grep '^+[^+]' | grep -v '/zh-hans/' | cut -c2- > /tmp/verify-zh-hant.txt
wc -l /tmp/verify-zh-hant.txt   # 0 行＝沒有新增繁中，記 N/A
python3 ~/.claude/skills/claim-check/scripts/copy_gate.py /tmp/verify-zh-hant.txt
```

- `.html` 不能省：`<title>`、meta description、`404.html` 的字不在 `.md` 裡（`*` 會跨子目錄）。
- 整頁新增時會誤報（切到別語系的行、引文原詞、`opencc` 把「游標」「了解」當簡體）。不過時用 `grep -n '<命中字>' /tmp/verify-zh-hant.txt` 逐行看；判定是誤報的要列出那幾行和理由，不能只寫通過。
- 裝不到這支腳本或 `opencc` 時寫「copy_gate 未跑」，不要當作通過。
- 文案是否等於核准稿，看 PR 引的核准留言逐字比對。

## 3. 390px／1280px 截圖走查

瀏覽器只用 `playwright-cli`（`agent-browser` skill）：每個指令帶 `-s=<task>`、headless、不帶 `--profile`。

先開本機伺服器（另一個終端，或執行環境的背景服務功能；結束時停掉）：

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory public
```

截圖放 repo 外，不要 commit。在 repo 外的目錄跑，`playwright-cli` 的 `.playwright-cli/` 也才不會落在 repo 裡。

390 和 1280 分開 session。390 用裝置模擬（`open --mobile`）再 `resize 390 844`；只在桌面模式 `resize` 會忽略 viewport meta，缺了也照樣通過。

```bash
mkdir -p /tmp/verify-<task> && cd /tmp/verify-<task>
# 390 輪
playwright-cli -s=<task>-m open --mobile about:blank
playwright-cli -s=<task>-m resize 390 844
# 1280 輪：另一個 session，不帶 --mobile
playwright-cli -s=<task>-d open about:blank
playwright-cli -s=<task>-d resize 1280 800
```

每一頁、兩個 session 各跑（`<s>` 是 `<task>-m` 或 `<task>-d`）：

```bash
playwright-cli -s=<s> goto http://127.0.0.1:8765/zh-hant/
playwright-cli -s=<s> eval '() => "innerWidth=" + innerWidth + " overflow=" + (document.documentElement.scrollWidth - document.documentElement.clientWidth)'
playwright-cli -s=<s> screenshot --full-page --filename=zh-hant-<s>.png
playwright-cli -s=<s> console error
```

收尾，兩個 session 各做一次。瀏覽器程序的指令列沒有 session 名，`pgrep -fl <task>` 只看得到 daemon，所以要在 close 前記下 daemon 底下整棵程序的 PID：

```bash
D=$(pgrep -f "cliDaemon\.js <s> ") && ps -axo pid=,ppid= | awk -v root="$D" '{pp[$1]=$2} END{keep[root]=1; do{n=0; for(p in pp) if(!(p in keep) && (pp[p] in keep)){keep[p]=1;n++}}while(n); for(p in keep) print p}' > pids-<s>.txt
wc -l < pids-<s>.txt                                  # 要大於 1（daemon 加瀏覽器）
playwright-cli -s=<s> close
sleep 2; ps -o pid=,comm= -p "$(paste -sd, pids-<s>.txt)"   # 沒有輸出＝沒有殘留
```

- 有輸出＝有殘留。只能 kill 這份清單裡、自己開的程序。
- daemon 先死掉時 `pgrep` 找不到它，清單做不出來；所以開完 session、走查前就先跑一次上面前兩行。
- WebKit 的 `com.apple.WebKit.*` 子程序、Chromium 的 `chrome_crashpad_handler` 掛在 PID 1 下，不在清單裡；實測主程序結束後它們跟著結束。

- 走查範圍：PR 改到的每一頁，每頁至少 `en`、`zh-hant`；改到版型或 CSS 時再加一個字串長的語系（`de`）和一個 CJK 語系（`ja`）。
- 通過標準：390 輪 `innerWidth=390`、1280 輪 `innerWidth=1280`（390 輪印出 980 之類的值＝缺 viewport meta，不過）、`overflow=0`、console 0 error，而且截圖看過（不只是拍了）。
- 整頁截圖太長看不清時，用 `eval` 把要看的段落 `scrollIntoView()`，再不帶 `--full-page` 截一張。
- PR 牽涉 Safari 時，兩個 `open` 加 `--browser=webkit` 再走一輪（390 輪保留 `--mobile`）。
- 本機伺服器不套用 `public/_headers`（CSP）和 `public/_redirects`，GTM 在本機也不載入。這三項不能靠走查證明，看第 1 節的對應檢查。

## 4. 反向檢查

PR 修了什麼，就暫時撤掉修正，確認對應檢查或走查會紅，再還原。撤掉仍綠＝沒測到，要寫出來。不 push。下面四個是確認過會紅的範例：

| 弄壞什麼 | 指令 | 要看到 |
|---|---|---|
| 連結（只改副本） | `rm -rf /tmp/verify-site && cp -R public /tmp/verify-site && sed -i '' 's#href="/zh-hant/support/"#href="/zh-hans/nope/"#' /tmp/verify-site/support/index.html && python3 scripts/check_links.py --root /tmp/verify-site` | 列出 `/zh-hans/nope/`，退出碼 1 |
| 核准文案 | 在 `public/zh-hant/claude-code-markdown-viewer/index.html` 任一 `<h2>` 改一個字，跑 `python3 scripts/check_copy445.py` | `AssertionError`，退出碼 1 |
| 版面溢出 | 走查中執行 `playwright-cli -s=<s> eval '() => { const d = document.createElement("div"); d.textContent = "x".repeat(400); document.body.append(d); return document.documentElement.scrollWidth - document.documentElement.clientWidth }'` | 大於 0 |
| 手機寬度（只改副本） | `rm -rf /tmp/verify-site && cp -R public /tmp/verify-site && sed -i '' '/<meta name="viewport"/d' /tmp/verify-site/zh-hant/index.html`（在 repo 根目錄跑），另開一個埠服務這份副本，用 390 session 走那一頁 | 頁面標題正確（不是 404）且 `innerWidth=980`，不是 390 |

- `check_copy445.py` 只管 `scripts/copy445/data.py` 列的頁面，改別頁它照樣綠。先確認你要測的檢查有涵蓋那一頁。
- 測「重產的頁面要和 commit 一樣」時，改 `scripts/` 的來源字串後要在驗證 worktree 暫時 commit 再重產，`git status --porcelain` 才只反映產出的差異；做完 `git reset --hard HEAD~1`（只限自己的 detached worktree）。
- 還原後 `git status --porcelain` 要是空的。

## 5. CI

```bash
gh pr checks <PR號> -R redtear1115/mars-dawn-website
```

- `check` 要綠，而且 run 對應你驗的 SHA。PR 上 `deploy` 是 skipped，正常。
- PR 動到 `scripts/**` 或 `.github/**` 時，`check` 跑的是 PR 自己那份檢查，綠燈不算擔保；要逐行看那部分 diff（見 [README](../../../README.md) 的 Theme submissions）。

## 6. 結論怎麼寫

結論（CONFIRMED／REFUTED／INCONCLUSIVE）、P1～P4、複驗與停止條件、PR 留言格式、驗證模型怎麼記，都照 `pr-verify` skill（使用者層級），這裡不重寫。該跑的沒跑成、CI 未完，一律不寫 CONFIRMED。
