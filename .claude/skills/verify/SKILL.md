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
git diff -U0 origin/main...HEAD -- 'public/zh-hant/*.md' \
  | grep '^+[^+]' | grep -v '/zh-hans/' | cut -c2- > /tmp/verify-zh-hant.txt
wc -l /tmp/verify-zh-hant.txt   # 0 行＝沒有新增繁中，記 N/A
python3 ~/.claude/skills/claim-check/scripts/copy_gate.py /tmp/verify-zh-hant.txt
```

- 裝不到這支腳本或 `opencc` 時寫「copy_gate 未跑」，不要當作通過。
- 文案是否等於核准稿，看 PR 引的核准留言逐字比對。

## 3. 390px／1280px 截圖走查

瀏覽器只用 `playwright-cli`（`agent-browser` skill）：每個指令帶 `-s=<task>`、headless、不帶 `--profile`。

先開本機伺服器（另一個終端，或執行環境的背景服務功能；結束時停掉）：

```bash
python3 -m http.server 8765 --bind 127.0.0.1 --directory public
```

截圖放 repo 外，不要 commit。在 repo 外的目錄跑，`playwright-cli` 的 `.playwright-cli/` 也才不會落在 repo 裡：

```bash
mkdir -p /tmp/verify-<task> && cd /tmp/verify-<task>
playwright-cli -s=<task> open about:blank
playwright-cli -s=<task> resize 390 844          # 再用 1280 800 重做一輪
playwright-cli -s=<task> goto http://127.0.0.1:8765/zh-hant/
playwright-cli -s=<task> eval '() => innerWidth + " overflow=" + (document.documentElement.scrollWidth - document.documentElement.clientWidth)'
playwright-cli -s=<task> screenshot --full-page --filename=zh-hant-390.png
playwright-cli -s=<task> console error
playwright-cli -s=<task> close
pgrep -fl <task>                                 # 沒有輸出＝沒有殘留
```

- 走查範圍：PR 改到的每一頁，每頁至少 `en`、`zh-hant`；改到版型或 CSS 時再加一個字串長的語系（`de`）和一個 CJK 語系（`ja`）。
- 通過標準：寬度印出 390／1280、`overflow=0`、console 0 error，而且截圖看過（不只是拍了）。
- 整頁截圖太長看不清時，用 `eval` 把要看的段落 `scrollIntoView()`，再不帶 `--full-page` 截一張。
- PR 牽涉 Safari 時，用 `open --browser=webkit` 再走一輪。
- 本機伺服器不套用 `public/_headers`（CSP）和 `public/_redirects`，GTM 在本機也不載入。這三項不能靠走查證明，看第 1 節的對應檢查。

## 4. 反向檢查

PR 修了什麼，就暫時撤掉修正，確認對應檢查或走查會紅，再還原。撤掉仍綠＝沒測到，要寫出來。不 push。下面三個是確認過會紅的範例：

| 弄壞什麼 | 指令 | 要看到 |
|---|---|---|
| 連結（只改副本） | `rm -rf /tmp/verify-site && cp -R public /tmp/verify-site && sed -i '' 's#href="/zh-hant/support/"#href="/zh-hans/nope/"#' /tmp/verify-site/support/index.html && python3 scripts/check_links.py --root /tmp/verify-site` | 列出 `/zh-hans/nope/`，退出碼 1 |
| 核准文案 | 在 `public/zh-hant/claude-code-markdown-viewer/index.html` 任一 `<h2>` 改一個字，跑 `python3 scripts/check_copy445.py` | `AssertionError`，退出碼 1 |
| 版面溢出 | 走查中執行 `playwright-cli -s=<task> eval '() => { const d = document.createElement("div"); d.textContent = "x".repeat(400); document.body.append(d); return document.documentElement.scrollWidth - document.documentElement.clientWidth }'` | 大於 0 |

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
