# 上游維護

## Remote

- Fork：`origin` → `https://github.com/SanHsien/video-autopilot-kit.git`
- 原作者：`upstream` → `https://github.com/Hao0321/video-autopilot-kit.git`
- 追蹤分支：`main`

## 檢查新提交

```powershell
git fetch upstream main
python tools\check_upstream_updates.py --strict
```

本 fork 與上游目前都有自己的 `v0.13.0`，且指向不同 commit／產品內容。不要用
`git fetch upstream --tags` 把兩邊 tag 拉進同一 namespace；需要比對上游 tag 時使用
`git ls-remote --tags upstream`，並以 commit SHA 而非同名 tag 作審查水位。

工具會以 `tools/upstream_baseline.json` 的 `reviewed_through` 為起點，列出所有未審查提交。
有新提交或檢查失敗時，`--strict` 回傳非零；排程 workflow 也會因此明確失敗。

## 審查清冊

每次只做一次批次審查：

1. 讀 commit 主旨與變更檔案。
2. 判斷是否與 fork 修正、測試、Windows/CJK 路徑或文件衝突。
3. 可直接同步的提交用 merge/rebase；只需要部分修正時 cherry-pick 或重新實作最小差異。
4. 跑 focused pytest、`system_health.py --quick`；碰到影音模組再跑 full health。
5. 在 `docs/DECISIONS.md` 記錄採用／略過理由。
6. 驗證完成後才把 baseline 推進到已審查的完整 40 字元 SHA。

Baseline 代表「已審查」，不代表「全部已合併」。

## 2026-11-21：審至 `61c19a6`

- commit：`5bf9bce..61c19a6` 共 5 筆（v0.28.0、v0.28.1 與兩個 merge）；v0.28.0 指出的 `channel_state.json` 複製位置與經營指南腳本路徑錯誤，本 fork 也有，以自有實作補上（狀態檔維持 `src/`，不跟上游搬 `data/`），其餘不引用。
- PR：`#34`、`#35`（已合併，即上述 commit）、`#39`、`#40`（open，改的 `install_or_upgrade.py` 與 Editkin 版範例 02 在本 fork 不存在），未收。
- issue：`#36`–`#38` 皆不適用（本 fork 無 bootstrap 安裝器、範例 02 實跑結束碼 0、無 `architecture_gate.py`）。

分類、隱藏內容掃描與觸發條件見 [`DECISIONS.md`](DECISIONS.md) 同日條目。水位：commit `61c19a6`、PR #40、issue #38。

## 2026-11-10：審至 `5bf9bce`

- commit：`a50c73b..5bf9bce` 共 4 筆（v0.26.0 長片流程、v0.27.0 Editkin 0.16.0 安裝說明），不引用；34 個變更檔中本 fork 也有的只有 6 個文件檔。
- PR：`#32`、`#33`（皆已合併，即上述 commit），未收。
- issue：無新編號，水位維持 `#31`。

分類、隱藏內容掃描與觸發條件見 [`DECISIONS.md`](DECISIONS.md) 同日條目。水位：commit `5bf9bce`、PR #33、issue #31。

## 2026-10-25：審至 `a50c73b`

- commit：`b449e7a..a50c73b` 共 16 筆（v0.24.0–v0.25.0），不引用；v0.25.0 退役本 fork 仍在用的 `silent_vlog_maker` 與 render 端。
- PR：`#24..#29`；#25（Shorts gate 惡意輸入）與 #26（gate fail-closed、Ken Burns、bloom、QA、色彩標記等）中
  本 fork 實測存在的缺陷以自有實作補上，其餘未收。
- issue：`#30` 為 Editkin 桌面 app GPU 預覽問題，不適用。

分類與證據見 [`DECISIONS.md`](DECISIONS.md) 同日條目。水位：commit `a50c73b`、PR #29、issue #30。

Pillow 12.3.0 的 high/critical image-input 修補在 Pillow 13；fork 對 Path 1 分層要求 Python
3.12+（`requirements-path1.txt` 下限 `Pillow>=13`），核心 Python 3.9 支援不變。若官方有已修補且支援舊 Python 的
Pillow 12.x，或 image processing 再宣告為 Python 3.9 功能，必須重評。2026-10-26 複查：上游 `main` 仍為
`a50c73b`，PR 水位 29、issue 水位 30 沒有新項目；PR #22／#24／#25／#26 現行 head 已做判準八隱藏內容掃描，結果見
`DECISIONS.md` 2026-10-26。

## 2026-09-30：審至 `b449e7a`

- commit：`6dc9ad8..b449e7a` 共 29 筆，全部不引用；分類與證據見 [`DECISIONS.md`](DECISIONS.md) 同日條目。
- PR：`#17..#23`（皆屬上游 Editkin／發佈／協作流程），未收。
- issue：`#15`、`#16` 為 gate 相關回報，本 fork 實測皆不受影響。

水位已寫入 `tools/upstream_baseline.json`：commit `b449e7a`、PR #23、issue #16。

## 2026-08-31：bounded review 至 v0.23.0 的兩個 release commit

本輪實讀先前列為未逐檔判讀的 `1ec32f4` 與 `b74b3be`。前者改 52 檔、+3,688/-2,183 行，
後者改 126 檔、+10,021/-7,519 行；兩者都重寫 release／sync、publish hub、Shorts gate 與
大量技能／知識內容，不是可獨立 cherry-pick 的修正。

`1ec32f4` 的 `src/` 仍含 `Hao0321` 身分、release URL 與私人品牌內容；`b74b3be` 仍把
release manager 指到 `Hao0321/video-autopilot-kit`。這直接命中既有 U21-01 的公開 fork 身分與
release-channel 阻擋，因此**不採用**，也不推進 `reviewed_through`。

下一個可執行切片是 `eeea298..74041fc` 的 10 個跨平台 updater／release 修正：僅在逐檔證明
不碰上游 release identity、私人內容、或本 fork CapCut/Path 1 輸出契約後，才可另行採用；驗收為
focused pytest 加 `python src/system_health.py --quick`。本輪未跑影音 full health，因為沒有修改本 fork 程式。

## 2026-08-12：上游 v0.13.0 commits、issues、PR review

本輪審查上游 `main` 從 `de4cef7` 到 `0aeaf48` 的三個 commits，並檢查全部 issues／PR：

- 上游沒有 standalone issue；GitHub 顯示的 3 個 open issues 全是 PR #1、#2、#3。
- PR #4、#5、#6 已合併，依序形成下表三個 `main` commits。
- PR #3 仍是 draft，檢查 head `196050992cdff7622afb706fbc36f98bd8be57c1`，沒有 CI checks。
- PR #1、#2 沒有新 commit 或狀態變化，維持 2026-08-09 的 superseded 結論。

| Commit／PR | 結論 | 理由與證據 |
|---|---|---|
| `fb1fc8f` / PR #4 safe updater + storage lifecycle | **不直接合併；拆成後續 fork migration。** | Updater 的 project ID、channel、release notes 與 Skill auto-update 都指向 `Hao0321`；本 fork 已有不同內容的 `v0.13.0` 與 Path 1 GUI/EXE，原樣採用會把 fork 判成 CURRENT，或在後續版本用上游 managed files 取代 fork。Shorts 成片也從 `<spec name>.mp4` 改為 `current.mp4`，是需要 GUI、文件、回溯相容與清理失敗測試的輸出契約變更。 |
| `f4527c4` / PR #5 deterministic archive normalization | **概念採用、程式暫緩。** | UTF-8/LF 正規化後 deterministic ZIP 的作法合理，且上游兩次 build hash 相同；但程式只存在於目前不相容的 updater，等 fork 自己的 source-release contract 定案後再移植。 |
| `0aeaf48` / PR #6 release date | **略過。** | 只修改上游 v0.13.0 CHANGELOG 日期，不能覆蓋本 fork 已在 2026-08-09 發布的同名版本紀錄。 |
| PR #3 `Harden video autopilot production workflow` | **維持 deferred，等離開 draft 且 head 改變後重審。** | 量測分鏡格線、正式 MP4 contact sheet、口白試聽與音訊 QA 原則有價值；但 PR 新增第二套 `skills/video-autopilot/`，與上游剛合併的 `codex-skill/video-autopilot/` 重複，且要求 `output/final_v[N].mp4`，直接違反 PR #4 的 current-only/versioned-output blocked 契約。YT_music／ACE-Step 也不是此 repo 可驗證的內建依賴。 |

### 阻擋直接合併的 findings

| ID | 嚴重度 | Finding | 處理 |
|---|---|---|---|
| U13-01 | High | 上游 updater 的發行身分與 channel 硬編碼為 `Hao0321/video-autopilot-kit`；同名 `v0.13.0` 又讓本 fork 無法用 SemVer 區分兩套內容。 | 不引入 updater／Skill auto-update。若未來採用，必須先建立 fork 專用 project/channel、升版與從現行 `98bccee` 遷移的測試 fixture。 |
| U13-02 | High | 實際上游 release ZIP（SHA-256 `7952d314305c19e8ad60101dbc4268432ea57ff2e4d63bc05b71b0c19005529a`）有 125 entries，但沒有 `.gitignore`；同時 manifest 的 deny pattern 沒命中仍存在的 `D:/creator0321_YT_Claude/assets/bgm`，release self-test 仍回 GREEN。 | 不把該 ZIP／manifest 當 fork 發布來源；fork 保留自己的中性路徑契約與媒體 ignore。未來 source archive 必須把 `.gitignore` 列為 required 並用 regression test 驗證私人路徑。 |
| U13-03 | Medium | `finalize_success()` 先永久刪 transient，再做 registered-path 與 output-policy 驗證；後段失敗時 debug evidence 已消失，不符合 fail-closed cleanup。 | storage lifecycle 暫不接入正式 Shorts；移植時須先完整 validate、再一次執行 cleanup，並覆蓋失敗不刪檔測試。 |
| U13-04 | Medium | 上游 PR #4–#6 沒有 GitHub checks；內建 self-test/full health 全綠，但 release archive 不含 pytest suite，無法證明 fork 的 public Shorts API、Windows GUI 與 EXE contract。 | 只把 upstream self-test 當補充證據；fork 仍以 `tools/dev_check.ps1` 與 Windows/Ubuntu CI 為合併 gate。 |

### 本輪驗證

在 detached upstream worktree 實際執行：

```text
python -m compileall -q src install_or_upgrade.py
python src/storage_lifecycle.py selftest
python src/release_manager.py selftest
python src/system_health.py --quick
python src/system_health.py
python -m bandit -q -ll src/release_manager.py src/storage_lifecycle.py install_or_upgrade.py
```

compile、兩個 self-test、quick/full health 與 Bandit medium/high 均通過；另下載正式 release
assets，確認 channel/archive SHA-256 一致並逐項檢查 ZIP 內容。這些成功證據不消除上表的
fork identity、manifest coverage 與 cleanup ordering 問題。

## 2026-08-09：上游 open PR review

本輪檢查 [`Hao0321/video-autopilot-kit` 的兩個 open PR](https://github.com/Hao0321/video-autopilot-kit/pulls)。
兩者都建立於 2026-06、沒有 CI check，且目前 upstream/fork 已演進到 v0.12。

| PR | 結論 | 現行證據 |
|---|---|---|
| [#1 `fix: import crash in capcut_helpers + scrub residual author PII`](https://github.com/Hao0321/video-autopilot-kit/pull/1) | **不合併；已被後續實作完整取代。** PR 對目前上游標示 conflicting，舊 `DEFAULT_CAPTION_KEYWORD_MAP` rename 也會倒退現行公開 API。 | `import capcut_helpers` 成功；`text_style.py` 在需要 `Path.home()` 的分支內 lazy import；現行 `EXAMPLE_KEYWORD_MAP` 是中性示例並保留 zero-config filename matching；PR 指出的六個私人 identifier 在 `src/capcut_helpers/` 全數不存在。 |
| [#2 `fix: add missing pathlib import in text_style.py`](https://github.com/Hao0321/video-autopilot-kit/pull/2) | **不合併；同一 bug 已被後續 lazy import 修復。** 直接 cherry-pick 只會多一個重複 global import。 | `get_capcut_font_path()` 的 SystemFont 分支在使用前執行 `from pathlib import Path`；package import 與完整 Windows health 均成功。 |

聚焦驗證：

```powershell
.venv\Scripts\python -c "import sys; sys.path.insert(0, 'src'); import capcut_helpers"
rg -n -i "hao0321|game\.hao0321|HAO SURVIVOR|01-42-43|01-44-29|01-44-04" src\capcut_helpers
```

第二個指令預期找不到結果（exit 1）。本輪沒有推進 `tools/upstream_baseline.json`：兩個 PR
都不是 `upstream/main` 的新 commit，baseline 仍正確代表 main 已審查到的 SHA。

## 2026-08-22：上游 v0.14–v0.21.1 批次審查

本輪從 `0aeaf48` 審到 `6dc9ad8`，共 11 個 commits、216 檔案、+42,129/-1,576 行。
結論是整批不合併，watermark 推進到 `6dc9ad8`；決策全文見
[`DECISIONS.md`](DECISIONS.md)。

| Commit | 主題 | 結論 |
|---|---|---|
| `fc4d818` | publish complete video autopilot architecture (#7) | 不合併 |
| `9c93c9a` | normalize skill sync across platforms | 不合併 |
| `874cf7d` | v0.14 design and 3D systems (#8) | 不合併 |
| `5b00400` | v0.15 templates and cinematic craft (#9) | 不合併 |
| `0a44171` | v0.16 unified publishing hub (#10) | 不合併 |
| `ec08927` | v0.16 migration metadata (#11) | 不合併（只動上游 release manifest） |
| `3e705ad` | architecture v6.3 cleanup gate (#12) | 不合併 |
| `1bce604` | v0.19 architecture v7 and unified publishing | 不合併 |
| `59b78cc` | ignore local workflow drafts | 不合併（只動上游 `.gitignore`） |
| `cdb2524` | self-authored motion runtime v0.21.0 | 不合併 |
| `6dc9ad8` | v0.21.1 patch | 不合併 |

### 阻擋合併的 findings

| ID | 嚴重度 | Finding | 處理 |
|---|---|---|---|
| U21-01 | High | 上游把共用模組改回私人工作副本的樣子：`src/` 的共用檔案裡出現 `Hao0321`／`hao0321` 7 次、專案代號 `#000`–`#006` 18 次、`馬來西亞` 7 次、`桃園機場` 2 次、`IMG_5998` 1 次。本 fork 是公開 repo，且先前已把這些字串中性化。 | 不採用上游版本的共用檔案。日後若上游清乾淨，再以當時的程式重新評估。 |
| U21-02 | High | 共用檔案的改動綁在新架構上：`effects.py` 的 `apply_cinematic_grade()` 改呼叫 `visual_master.lut_filter_for_plan()`，其他共用檔新增 `art_direction`、`project_paths`、`publish_hub`、`editorial_templates` 等 import。 | 無法逐檔 cherry-pick。想要的個別能力以本 fork 自己的實作補。 |
| U21-03 | Medium | `src/system_health.py` 被改寫成精簡版，移除 TESTS／IMPORT_SANITY／CORE_FILES 三類分開報告與真 ffmpeg 測試集。 | 保留 fork 版本。上游版是降級，不採用。 |

Path 1（`path1_core.py`、`path1_gui.py`、EXE 打包）本批次上游完全沒有變更。

## 2026-08-22：上游 PR、issue、分支盤點

盤點當時上游有 **4 個 open PR、0 個 open issue、2 個分支**。之後只看編號更大的，不必重看這批。

| 上游 PR | 結論 | 理由（附證據） |
| --- | --- | --- |
| [#1](https://github.com/Hao0321/video-autopilot-kit/pull/1) import crash + 清除作者 PII | **不引用：本 fork 已涵蓋，且做得更完整。** | 它把 `HAO_CAPTION_KEYWORD_MAP` 改名為 `DEFAULT_...` 並清掉註解裡的專案代號。本 fork `grep -rn "HAO_CAPTION_KEYWORD_MAP" src/` 已無命中，`src/capcut_helpers/` 也沒有 `#00x`／人名／地名等識別字串。方向與本 fork 一致，只是我們先做了。 |
| [#2](https://github.com/Hao0321/video-autopilot-kit/pull/2) `text_style.py` 缺 pathlib import | **不引用：本 fork 沒有這個 bug。** | 本 fork 的 `from pathlib import Path` 在 `apps_glob` 分支內（`text_style.py:44`），呼叫前就已匯入。 |
| [#3](https://github.com/Hao0321/video-autopilot-kit/pull/3) Harden production workflow | **維持 deferred**（2026-08-12 已判定）。仍是 draft，head 未變。 | 它新增第二套 `skills/video-autopilot/`，與上游已合併的 `codex-skill/video-autopilot/` 重複，且要求 `output/final_v[N].mp4`，違反 current-only 輸出契約。 |
| [#13](https://github.com/Hao0321/video-autopilot-kit/pull/13) release v0.21.2 | **不追。** | 這是下一版 release 的 draft，合併後會成為 `main` 的 commit，由 commit 審查處理。本 fork 已於 2026-08-22 判定 v0.14–v0.21.1 整批不合併（見上方 U21-01～03）。**v0.21.2 已於 2026-08-23 實查完畢**，結論同為不引用，逐項證據與觸發條件見下方同日段落。 |

分支只有 2 個，都是上述 PR 的 head，沒有獨立資訊量。上游目前 0 個 open issue。

### 分支

已逐一與上游預設分支比對（不是只數數量）。**這段當時的敘述有誤，已於 2026-08-23 更正**：
`release/v0.21.2` 帶著 1 個獨佔 commit（`62f44e6`）。兩條分支都是 open PR 的 head，結論不變。

### 水位

- PR：已看到 **#13**（`reviewed_pr_through`）
- issue：**0 個**，`reviewed_issue_through` 記 0 表示「盤點過、當時沒有」
- 記在 `tools/upstream_baseline.json`。

## 2026-08-23：把 v0.21.2 的「大概率同理」換成實查結果

上一輪對 PR #13（release v0.21.2）寫的是「大概率同理，屆時仍逐筆確認」。那是預測，不是結論。
今天實際打開 `62f44e6` 逐項看完，結論仍是**不引用**，但理由現在可以查證：

| 檢查 | 實查結果 |
| --- | --- |
| U21-01（共用模組被改回私人工作副本）是否已改善 | **沒有。** 在 `upstream/release/v0.21.2` 的 `src/` 底下：`Hao0321` 命中 4 個檔、`hao0321` 1 個、`馬來西亞` 6 個、`桃園機場` 2 個、`IMG_5998` 1 個，專案代號 `#000`–`#006` 仍散在 `text_style.py`（7 次）、`color_calibration_lab.py`、`composition_runtime.py`、`knowledge_lifecycle.py`、`review_loop.py` 等。本 fork 是公開 repo 且已把這些字串中性化，合併等於倒退。 |
| U21-02（改動綁在本 fork 沒有的新架構上）是否仍成立 | **仍成立，而且更明顯。** 這一版的主題是 caption 的 `chip` 種類與 `persistent_label_policy: intro`，兩者的渲染端在 `src/caption_director.py`——**本 fork 沒有這個檔案**。`src/publish_hub.py`（+69）同樣不存在於本 fork。只搬 `shorts_gate.py` 那 25 行會讓 gate 放行一種本 fork 渲染不出來的字幕。 |
| 是否有可獨立取用的錯誤修正 | **沒有。** 逐檔看過：`shorts_autopilot.py` 的 +186 行是新功能（editorial fingerprint，schema 名為 `hao.editorial-fingerprint/v1`／`hao.motion-composition/v1`，連 schema 名都帶作者識別）；`caption_director.py`／`shorts_gate.py` 是新增 `chip` 種類；`motion_asset_pack.py`、`mediastorm_craft.py`、`silent_vlog_maker/shorts_vertical.py` 跟著同一條線。沒有一筆是「本 fork 也有的缺陷」。 |

**觸發條件**（下次什麼情況要回來重看）：上游把 `src/` 的私人識別字串清乾淨（重跑上表第一列的
五個 grep 應為零命中），或本 fork 自行實作 `caption_director` 等對應層。兩者發生前，這一批不必
再評估。

### 更正上一輪的分支敘述

上一輪的「分支」小節寫「沒有任何分支帶著獨佔 commit」。**那句話是錯的**：`release/v0.21.2`
相對 `upstream/main` 有 1 個獨佔 commit（`62f44e6`），也就是本段評估的對象。正確的說法是：
上游 2 條分支都是 open PR 的 head，其中 `release/v0.21.2` 帶有尚未併入 `main` 的 release commit。

### 增量

`6dc9ad8`（水位）之後 `upstream/main` **0 個新 commit**；open PR 最大仍是 #13、open issue 仍為 0，
水位不動。

## 2026-12-25：審至 `d477998`（上游已退役）

- commit：4 筆，都是 v0.29.0 退役版，不引用。上游已停止維護。
- PR：`#41` 就是這次退役。

理由見 [`DECISIONS.md`](DECISIONS.md) 同日條目。
