# 維護決策

## 2026-11-21：上游 5 個 commit（v0.28.0、v0.28.1）、PR #34、#35、#39、#40 與 issue #36–#38 審查（v0.28.0 的兩處路徑更正以自有實作補上）

**決定**：`reviewed_through` 推進至 `61c19a6`、PR 水位 33 → 40、issue 水位 31 → 38。
`5bf9bce..61c19a6` 共 5 筆、65 檔、+2,353/-827（`git diff --shortstat 5bf9bce upstream/main`）；本 fork 也有的檔只有 9 個
（`ci.yml`、`CHANGELOG.md`、`README.md`、`README.en.md`、`examples/README.md`、`knowledge/README.md`、`knowledge/ops-automation.md`、
`src/interview_autopilot.py`、`src/system_health.py`）。

| 範圍 | 結論 | 證據與理由 |
| --- | --- | --- |
| `96bc1c0`（PR #34，v0.28.0）中 `channel_state.json` 複製位置與經營指南的腳本路徑 | 採用（自有實作，非 cherry-pick） | 本 fork 實測有同類缺陷：`src/channel_tracker.py` 讀 `src/channel_state.json`，但 `examples/README.md`、`knowledge/ops-automation.md` 與 `interview_autopilot._schedule()` 的 SKIP 提示都叫使用者複製到 repo root，照做之後 tracker 仍讀不到；指南裡的 `plan_gate.py`、`script_gate.py`、`delivery_qa.py`、`system_health.py` 是裸檔名，從 repo root 跑不起來。上游改把狀態檔搬到 `data/`；本 fork 不搬（會讓既有 `src/channel_state.json` 失效），改讓提示由 `channel_tracker.STATE_PATH` 推出路徑、文件寫出實際位置與完整路徑。先寫的三個測試修正前皆紅 |
| `96bc1c0` 其餘（canonical Skill 複製防護、manifest Skill 路徑、`project_kernel`／`project_paths` 中央根目錄探索、`audit.config.json`、經營指南改為「不排程」） | 不引用 | 對應的 `codex-skill/`、`scripts/public_*`、`project_kernel*.py`、`project_paths.py` 在本 fork 不存在；「不排程」是上游的產品取向改寫，不是本 fork 的缺陷，本 fork 指南維持原排程建議 |
| `aa2b90a`（CI：Python 3.9 Linux leg 改 `ubuntu-24.04`） | 不引用（本 fork 已有） | 本 fork 2026-11-05 已自行做同樣處理（`ci.yml` 的 `runner: ubuntu-24.04`，見同日條目），結構相同 |
| `5b06dc8`（PR #35，v0.28.1，公開樹清理） | 不引用 | 改的是上游同步工具（`scripts/public_reference_filter.py` 等）、sync receipt 與模組改名（`mrbeast_*` → `high_information_editing`／`effect_source_map`）；本 fork 沒有這些模組，`src/system_health.py` 也不列它們，改名對本 fork 無作用 |
| `b48c7d9`、`61c19a6` | 不引用 | PR #34、#35 的 merge commit，無獨立內容 |
| PR #39／issue #36（`install_or_upgrade.py` 在非 ANSI 路徑回報 FAILED） | 不適用 | 本 fork 沒有 `install_or_upgrade.py`，也沒有上游 updater（2026-08-12 U13-01 不引入） |
| PR #40／issue #37（範例 02 在 v0.26.0 後結束碼 1） | 不適用 | 本 fork 的 `examples/02_caption_broll_match.py` 包的是 `caption_broll_matcher`，不是 Editkin workflow self-test；本機實跑結束碼 0 |
| issue #38（`architecture_gate.py` 找不到 Cleanup 評估器） | 不適用 | 本 fork 沒有 `src/architecture_gate.py` |

**隱藏內容掃描（判準八）**：對 `git diff 5bf9bce upstream/main` 的新增行找 `eval(`、`new Function`、`globalThis`、`global.require`、
200 字以上 base64、120 字以上 hex，皆 0 命中；行內 20 個以上連續空白夾內容（排除表格行）0 命中；超過 600 字元的新增行只有 2 行
（Skill 文件一段說明文字、`release-manifest.json` 的 `notes` 字串），無隱藏內容。`src/` 新增行的 `Hao0321`／`馬來西亞`／`桃園機場`／`IMG_5998` 0 命中。
PR #39、#40 的檔案清單以 `gh pr list --json files`（唯讀）確認；issue／PR 內文只當資料讀。

**觸發條件**：本 fork 引入 bootstrap 安裝器或 updater 時重看 PR #39 的 stdout 編碼處理；本 fork 改以 Editkin workflow 驅動範例時重看 PR #40；
上游若再調整 `channel_tracker` 狀態檔位置或 `interview_autopilot` 排程介面，重評本次自有實作與上游 `data/` 位置的差異。

## 2026-11-10：上游 4 個 commit（v0.26.0、v0.27.0）與 PR #32、#33 審查（無引用）

**決定**：`reviewed_through` 推進至 `5bf9bce`、PR 水位 33、issue 水位 31 不動（上游 issue 無新編號）。
`a50c73b..5bf9bce` 共 4 筆、34 檔、+2,324/-174（`git diff --shortstat a50c73b upstream/main`），全部不引用。

| 範圍 | 結論 | 證據與理由 |
| --- | --- | --- |
| `e459c03`／`8811e25`（PR #32，v0.26.0，head `e459c03`） | 不引用 | 公開長片流程 `create-longform`：新增 `workflow_longform.py`、`workflow_longform_runtime.py`、`workflow_chapter_contract.py`、`workflow_longform_contract.json`，並改 `workflow_contract.py`／`workflow_state.py`／`workflow_receipts.py`／`workflow_primitives.py`，另有 `codex-skill/`、`scripts/public_*`、`release-manifest.json`、`sync-receipt.json`。`git ls-files -- '*workflow_*' '*ditkin*' 'codex-skill/*' AUTOPILOT_MANIFEST.json` 在本 fork 零命中，34 個變更檔中本 fork 也有的只有 6 個文件檔（`CHANGELOG.md`、`README.md`、`README.en.md`、`SETUP.md`、`SETUP.en.md`、`TROUBLESHOOTING.md`），沒有任何 `src/` 共有檔。本 fork 無 Editkin v4 workflow（見 2026-08-30、2026-11-02 條目） |
| `06e2e61`／`5bf9bce`（PR #33，v0.27.0，head `06e2e61`） | 不引用 | 上游自述「只改文件與安裝說明」：安裝連結改指 Editkin 0.16.0、`EDITKIN_MCP_PROFILE=va`、`BLOCK_AESTHETIC`、`make_video`。全是 Editkin 桌面剪輯器的安裝與使用說明；本 fork 的 Path 1 不依賴也不打包 Editkin，照抄會讓本 fork 的 README／SETUP 把使用者導向它不使用的軟體，並蓋掉 fork 說明、開發段與回報分流。Editkin 0.16.0 轉為閉源 freeware 與本 fork 的 MIT 文件無關 |
| 本 fork 六個共有文件檔 | 未改 | 沒有任何一處是對本 fork 功能的缺陷更正；fork 對上游檔沒有新的改寫，故 `FORK.md` 無須登記 |

**隱藏內容掃描（判準八）**：對 `git diff a50c73b upstream/main` 全範圍找 `eval(`、`new Function`、`globalThis`、`global.require`、
200 字以上 base64、120 字以上 hex、行內 20 個以上連續空白夾內容，皆 0 命中；超過 600 字元的單行只有 1 行
（`public_workflow_distribution.py` 的 `WORKFLOW_EXECUTABLE_SOURCES` 檔名元組常數），無隱藏內容。
`src/` 增量 `Hao0321`／`馬來西亞`／`桃園機場`／`IMG_5998` 0 命中；新增行的 `Hao0321` 全是 Editkin 專案網址（作者署名連結）。
PR 內容以 `gh pr diff 32`、`gh pr diff 33`（唯讀）與本機 `git diff` 確認。

**觸發條件**：本 fork 引入 `workflow_contract.py`／Editkin 契約，或決定支援長片多章節流程時，重評 PR #32 的長片 DAG
設計；Editkin 授權或安裝方式若影響本 fork 文件所寫的整合邊界（`docs/INTEGRATIONS.md`）再回頭看 PR #33。

## 2026-11-06：pytest 9.2 新鮮度評估，維持相容性下限

**決定**：在 `.github/dependency-deferrals.json` 記錄 pytest 的 `deferredLatest: 9.2`；不改
`requirements-dev.txt` 的 `pytest>=9.1,<10`，也保留 Python 3.9 的 `pytest>=8.4,<9`。

**理由**：[9.2.0 變更紀錄](https://docs.pytest.org/en/stable/changelog.html#pytest-9-2-0-2026-10-27)
列出 `-c` 路徑檢查、parametrize 部分參數改為 keyword-only 與 plugin 匯入錯誤分類變更；
[PyPI](https://pypi.org/project/pytest/9.2.0/) 仍要求 Python 3.10+，與既有主線 marker 相容。
既有範圍已允許安裝 9.2.0，測試沒有需要提高下限的新版專屬功能；這是本次版本的評估紀錄，
不是禁止解析或安裝新版，也不改變 Python 支援承諾。pre-commit 與 Ruff 仍由既有有效延後條目涵蓋。

**重審條件**：PyPI 超過 9.2 時延後自動失效；若測試開始依賴 9.2 專屬功能，另行評估下限。

**本機驗證**：Python 3.14／pytest 9.2.0，strict 新鮮度檢查 exit 0；完整 Windows gate 的
compile、Ruff 與 pytest（249 passed、8 skipped）通過。受限環境使用
`PYTEST_ADDOPTS=--basetemp=.pytest_cache/freshness-validation-final` 與
`GIT_CEILING_DIRECTORIES=<worktree>/.pytest_cache`，避開共用暫存目錄 ACL 與父層 Git 探索。
完整 gate exit 1：`word_captions`、`screen_clean`、`av_util` 的 ffmpeg／ffprobe 呼叫遭
`PermissionError: [WinError 5]`；未完成完整媒體健康驗收。GitHub CLI 設定檔同樣遭拒絕存取，
無法核對 workflow 的 Dependabot open PR 條件；本機 strict 綠燈不代表遠端 workflow 已成功。

## 2026-11-05：Python 3.9 的 CI 測試 leg 釘在 ubuntu-24.04

**決定**：`.github/workflows/ci.yml` 的 ubuntu 的 Python 3.9 leg（matrix 新增 `runner: ubuntu-24.04`，`runs-on` 取 `matrix.runner || matrix.os`，job 名稱不變）改在 `ubuntu-24.04` 執行；其他 Python 版本與 Windows／macOS 不動。

**理由**：`ubuntu-latest` 已換成 Ubuntu 26.04，`actions/setup-python` 在該映像沒有 Python 3.9（官方 versions-manifest 的 3.9.25 只有 22.04、24.04），Set up Python 步驟會失敗：`The version '3.9' with architecture 'x64' was not found for Ubuntu 26.04`。此舉保住既有 Python 3.9 支援宣告的測試，不縮減矩陣。

**重審條件**：`ubuntu-24.04` runner 退役或停止支援 Python 3.9、`setup-python` 補上 26.04 的 3.9 build、或決定放棄 Python 3.9 支援時，移除此釘版。

## 2026-11-02：上游 issue #31 分流

**裁決：不採用，不適用本 fork，ROADMAP 不留列。** #31（hoskin2668-bot，「Video Autopilot v0.25.0 contract validation fails with Editkin v0.15.0」，open）
報的錯是 `WorkflowError: engineContinuity.motionSchemas requires current composition and scene schemas`，出自上游 `engine_continuity.py`
的 `workflow_contract.py create`／`contract` 驗證階段。

證據：`git ls-files | grep -iE "engine_continuity|workflow_contract|publish_hub"` 在本 fork 零命中；本 fork 沒有 v4 workflow contract 與
Editkin 引擎銜接（見 2026-08-30 條目對 Editkin v4 轉向的結論），所以該驗證邏輯不存在，缺陷不在本線。上游無 commit 增量（`a50c73b` 仍是 tip，behind 0），PR 無新增（水位 29）。

重看條件：本 fork 引入 `workflow_contract.py` 或 Editkin 契約驗證時，連同上游對 #31 的修法一併評估。`reviewed_issue_through` 推到 31。

## 2026-10-26：第二輪深度掃描（只看本 fork 自家程式；缺陷已各自修並附重現測試）

修了什麼見 `CHANGELOG.md` Unreleased 的 Fixed 段。刻意**不修**、列為觀察清單（上游原有程式，或風險低且要動行為）：

- `interview_autopilot` 的 `ep` 直接組進路徑（`../` 可穿出 `PLAN_ROOT`）。只有本機 CLI 使用者自己能傳，
  不構成跨信任邊界；若日後包成服務或讓第三方餵 `ep` 再加 `[A-Za-z0-9_-]+` 驗證。
- `shorts_autopilot.scan` 見到既有的 `_work/*.mp4` 就當成正規化完成，中斷過的半成品會被沿用。要改成
  「寫暫存檔再改名」屬於產品行為變動，等有實際案例再做。
- `tools/check_dependency_freshness.py` 的延後名單用 `name.lower()` 比對，`pre_commit` 與 `pre-commit` 視為不同；
  目前兩邊都用連字號所以無影響，改名規範化前要先決定 PEP 503 全規則。
- `build_exe.py` 的 `app_version` 與 `path1_core.APP_VERSION` 是兩份字面值，目前都是 `0.13.0`；改版時要同步。
- `path1_gui._poll_events` 若事件處理丟例外就不再重排下一輪輪詢；目前找不到可觸發的輸入，只記錄。

## 2026-10-26：Path 1 要求 `Pillow>=13`（安全修補）；上游 PR 現行 head 隱藏內容掃描

- **採用**：`requirements-path1.txt` 的 Pillow 下限由 12.3 升到 13。GitHub advisory 查到 Pillow
  `<= 12.3.0` 有多筆 critical／high（例 GHSA-5x8w-8jj5-q52h：crafted FPX 影像堆積溢位，修補版 13.0.0），
  而 Path 1 會開啟使用者選的本機影像。這是程式面的安全理由，不是為消新鮮度紅燈：新鮮度本來就綠
  （`.github/dependency-deferrals.json` 的 Pillow 條目因此移除，下限已等於最新 minor）。Path 1 因此需 Python 3.12+，
  同檔 `numpy>=2.5` 本來就要 3.12+（Pillow 13 單獨只要 3.11+）；零依賴 gate 與 CI 的 Python 3.9 leg（另裝 `numpy>=1.26`／`Pillow>=10`，僅作測試用、不屬支援承諾）不變；`requirements-optional.txt` 的 Pillow 下限一併升到 13。
- **掃描（PLAYBOOK 判準八）**：取 `Hao0321/video-autopilot-kit` PR #22／#24／#25／#26 目前 head
  （`ba0db4d`、`adabe83`、`8da386f`、`f8a06cc`）與 `b449e7a..a50c73b` 全範圍 diff，找行內長空白後接內容、`eval(`、
  `new Function(`、`globalThis`／`global.require`、200 字以上 base64、120 字以上 hex、超過 600 字元的單行：
  只有縮排對齊的續行、`ast.literal_eval`／`_safe_eval`、自測用的 `exec(compile(_GUEST_STUB…))`（PR #26）與文件長行，無隱藏內容，不需拒收。
- **清理**：遠端分支 `claude/charming-sagan-ex1wvl`（`c7b1879`）與 `ci/job-names-20261024`（`8b3a511`）內容已在 `main`
  （後者為已 squash 合併的 PR #3，遠端早已刪除），無 open PR；`claude/charming-sagan-ex1wvl` 於推送後刪除。

## 2026-10-25：維護者決定採用上游三項改動（issue #4）

**決定**：維護者 2026-10-25 決定採用 issue #4 列出的三項（上一則審查原列為「需要維護者決定」），照上游做法移植、
不硬套 diff（兩邊無共同祖先；本 fork 保留自己較精準的 P3 整格佔位判斷與 P5）。每項都有測試釘住新行為。

| 項目 | 上游 | 本 fork 做法 | 影響範圍 |
| --- | --- | --- | --- |
| `TONEMAP_FILTER` `npl` 250 → 100 | PR #26 `c9e7936` | 只改 `silent_vlog_maker/constants.py` 的 `zscale=t=linear:npl=` 數值與註解；本 fork 沒有 `visual_master`，不併 `HDR_TO_SDR_FILTER` | 所有走 `TONEMAP_FILTER` 的 HDR（HLG／HDR10）→ SDR 輸出（`effects`、`pipeline`）：成品**變亮**（不再整體壓暗 2.5 倍；幅度依輸入而定，審查實測 HLG 灰 0x808080 的 YAVG 92 → 123）。SDR 素材不經此濾鏡，不受影響 |
| `plan_gate` P4 + `interview_gate` 來源 | Package D `aa53359`、`f8faa80` | P4 只認**行首**「合規：通過 YYYY-MM-DD 複核：姓名」：日期要真實且不在未來、要有真人複核人（`AI`／`codex` 等機器名不算）、含否定／待辦／佔位字不算、多個互相矛盾的章不算。`interview_gate` 成就來源只收 `url:`（http/https）、`file:`（檔案須存在，相對路徑以 `base_dir` 為準）、`sha256:`（64 位 hex）；每個字串欄位都掃佔位字（I-E）。`gate_core` 新增共用 `is_placeholder()`。`interview_autopilot plan` 加 `--reviewer`（預設 `profiles/show.md` 的 `HOST_NAME`），簽章帶當天日期與複核人，`_guest.py` stub 改教型別化來源。`examples/PLAN_TEMPLATE.md` 改為「合規：待複核」、`examples/05_interview_plan.py` 改用 `url:` 來源 | **gate 契約變嚴**：舊格式「合規：通過（政策 checklist 2026-01-01）」與自由文字來源（「來賓提供後台截圖」）現在一律 FAIL，既有規劃檔與 `_guest.py` 需改成新格式。影響 `plan_gate`、`interview_gate`、`interview_autopilot`、`gate_core`、`examples/05`、`SETUP*.md`、`knowledge/interview-show-playbook.md` |
| `_nchars` 半形 0.5 字 | PR #26 `shorts_gate.py` | 全形（東亞寬度 W／F）計 1、半形英數與符號計 0.5、空白不計；S-R 門檻 `SR_WARN=5`／`SR_FAIL=7` 字/秒**數值不變**（單位仍是「字」，上游同樣不調數值） | `shorts_gate` S-R 讀速：純中文字幕結果不變；英文與中英混排字幕等於放寬一倍（14 個英文字母停 1.2 秒，舊算法 11.7 字/秒 FAIL，現為 5.8 字/秒 WARN）。S-R 訊息字數改顯示一位小數 |

**已知限制（沿用上游，未加強）**：P4 複核人只擋精確的機器名單（`AI`、`codex` 等），屬君子協定；`file:` 只驗檔案存在、`sha256:` 只驗格式，I-B 不驗內容。要加強（前綴比對、剔除 HTML 註解、拒絕 `_guest.py` 自身）需另行決定。

**例外沿用上游的取捨**：P3 不採上游的「重複配對／標題=縮圖」剔除與 `is_placeholder` 整串判斷，沿用本 fork `c7b1879` 的整格佔位判斷（真標題含「概念一次」不誤判）；P5 同。

**觸發條件**：上游再調整 P4 簽章格式、來源型別或 `npl`／半形權重時，逐條比對；若實拍 HLG 素材覺得過亮，改回需先重測 Y 值並更新本條。

## 2026-10-25：上游 16 個 commit、PR #24–#29、issue #30 審查（PR #25 以自有實作補上）

**決定**：`reviewed_through` 推進至 `a50c73b`、PR 水位 29、issue 水位 30。PR #25 與 PR #26 指出的缺陷中，
本 fork 實測存在者以自己的最小修正補上（不 cherry-pick：上游已把 gate 拆成本 fork 沒有的
`*_validation.py`，且兩邊無共同祖先）；其餘不引用。

| 範圍 | 結論 | 證據與理由 |
| --- | --- | --- |
| PR #25（draft，`9e4e5a1`、`d2e64b3`、`8da386f`） | **自行實作** | 本 fork 實測：`gate_shorts(None)`／`[]` 拋 `AttributeError`；`place=123`、`what=[...]` 拋 `TypeError`；`platform=[...]` 拋 `unhashable`；壞掉的 `_scan.json`（非 dict row、字串數值）拋 `AttributeError`／`TypeError`；`in_sec < 0` 被放行。全部改成回 `SPEC ...` BLOCK，壞 `_scan.json` 的 clip／row 逐筆略過（單列 NaN 不再讓 S-Q 消失）；內嵌 self-test 的 `-1.5` 起點同步改為 `0.0`。上游範例改寫（`examples/04`）與 `CAPTION_COLOR_KEYS` 不收：本 fork 範例可用，顏色仍由 `resolve_color` 單一來源檢查 |
| PR #24（open，`adabe83`） | 不引用 | 33 檔，改動集中在 `publish_hub`／`workflow_*`／`review_policy`／`editkin_voiceover_gate`，本 fork 都沒有 |
| PR #26（draft，26 筆，`58a8e3b`..`f8a06cc`） | **部分自行實作** | 125 檔，其中與本 fork 共有 37 檔（程式與範例 24 檔，其餘 13 檔為 README／SETUP／knowledge 文件）。逐檔讀程式 diff、在本 fork 重現後，以自有最小修正補上：`gate_core` fail-closed（`ok=False` 無理由、缺 `fails`、零條 check）、`plan_gate` 佔位字（`PLAN_TEMPLATE.md` 原樣竟能 PASS）、`interview_gate` 成就／來源 `TODO` 殘留（`aa53359`）；`effects.kenburns_*` 的 `s=W:H` 讓 ffmpeg 直接拒絕、zoom 錨左上、pan 寫死 2400:1350 壓扁直式；`fx_lib.double_bloom` 透明黑滲入光暈；`constants` threads 缺 `-colorspace`；`shorts_vertical` 成品無色彩標記、相鄰拉丁色塊黏字（`c9e7936`、`be40a38`）；`quality_check.verify_output` 無音軌／probe 失敗回空 issues（`c0c71f5`）；`script_gate.load_vocab` 字串被拆成單字元、不收 `Path`（`b89e9a0`）；`shorts_gate.merge_rules` 收 NaN／字串／倒置死區；`text_overlay.signature_bottom` 框底 1679 超出本 fork SAFE_ZONE 1660；`examples/04` 文件寫 3 個 blocking 實為 2 個＋1 WARN |
| PR #26 其餘 | 不引用（其中三項已改採用，見上方 2026-10-25「維護者決定採用」條目） | `shorts_vertical`／`shorts_captions` 量寬換行、`TEXT_SAFE_RECT`：依賴本 fork 沒有的 `caption_director`／`art_direction`。backport／release／workflow_state／review_loop／outcome_learning／startup_update 等：本 fork 沒有對應模組。上游自述 CI 因私有 canonical receipt 不符而紅 |
| `14d368e`、`6afc789`（#27） | 不引用 | 把 `shorts_gate`／`script_gate`／`word_captions`／`shorts_vertical` 拆成 `*_commands.py`／`*_validation.py`／`caption_grouping.py` 等模組，是結構重組不是缺陷修正；可獨立的 gate 修正已由 PR #25 那列涵蓋 |
| `0a173d5`、`1b48784`、`f2ecc46`、`18b59d5`、`179ab30`、`dd6b058` | 不引用 | Cleanup bundle、release metadata、`scripts/public_*`、`sync-receipt.json`；共有檔 0 個 |
| `278fce0` | 不適用 | macOS `/var → /private/var` 實體暫存根，配合上游 path control；本 fork 的 `system_health.py` 是自有版本、沒有該 path control |
| `c203862`（#28） | 不適用 | 修 `scripts/public_privacy_gate.py` 的 UTF-8 span；本 fork 沒有此 gate |
| `cfd92c4`、`870e7d5`、`99aa305`（#29） | 不引用 | v0.25.0 退役 `silent_vlog_maker`、longform render、examples 01/03/06（共刪 23 個本 fork 仍在用的 `src/`／`examples/` 檔），改由 Editkin 桌面 app 渲染；與本 fork Path 1（ffmpeg + 可攜 EXE）方向相反 |
| issue #30（closed） | 不適用 | Editkin 0.15 Windows GPU 預覽 spawn 失敗；屬上游桌面 app，本 fork 不含 |

**觸發條件**：本 fork 決定改以 Editkin 渲染、或採用上游模組化的 gate 拆分時重評 `14d368e`／`6afc789`／`cfd92c4`；
上游若再修 gate 輸入驗證，逐條比對本 fork `_validate_spec_shape`／`gate_core` 是否仍缺；本 fork 若自寫字幕量寬
換行（`caption_director` 對應層），屆時重評 PR #26 的 `be40a38` 斷行；PR #26 合併進上游
main 時，其 commit 會出現在 commit 軸，以本列結論為準、只需比對合併後是否有新增改動。

## 2026-09-30：上游 29 個 commit、PR #17–#23、issue #15–#16 審查（無引用）

**決定**：全部不引用；`reviewed_through` 推進至 `b449e7a`。兩邊歷史無共同祖先，只能 `cherry-pick`；沒有任何一筆是可獨立引用且本機可驗的修正。

| 範圍 | 結論 | 證據與理由 |
| --- | --- | --- |
| `62f44e6`、`0f9c367`、`9252d89`、`1c660a8`、`1ec32f4`、`b74b3be` | 不引用 | 沿用 2026-08-30／08-31 結論：release／publish hub／Editkin 轉向，且 `src/` 仍含上游作者身分 |
| `23f87b6`、`6cf5681`、`59bb9f7`、`1fac054`、`cf60b58` | 不引用 | Editkin v4、imagegen filter runtime、battle plan、system_health 清單；本 fork 沒有對應模組（同 2026-08-30） |
| `eeea298`..`74041fc`（10 筆 updater／release 修正） | 不引用 | 前次列為下一切片：實查改動檔 `sync_canonical.py`、`release_integrity.py`、`release_manager_selftest.py`、`install_or_upgrade.py`、`sync-receipt.json` 本 fork 一個都沒有（0 命中）；共有的只有 `.github/workflows/ci.yml`、`examples/README.md`、`src/platform_compat.py`（macOS 字型順序，Windows 不執行） |
| `eebd50e`（#17）、`b4f672d`、`21e5e6a`（#19）、`411d985`（#20）、`9bb83f5`（#21）、#22 | 不引用 | 上游 Editkin 技能／design_runtime／MV 動態與 shot selection 文件與模組；87／4／13／9／2 檔中與本 fork 共有的檔案合計僅 1 個（`.gitignore`）或 0 個 |
| `52b3ee1`（#18） | 不引用 | 唯一共有檔 `src/longform_maker/script_gate.py`（+19/-7）放寬 chapter 問句規則並改名 `structure.chapter_no_question` → `chapter_no_progress`，會改動本 fork 2026-08-09 的 Shorts／script gate 校準契約；其餘 7 檔是上游 `scripts/public_*`、SKILL 文件 |
| `b449e7a`（#23）、`a1434c5` | 不引用 | 協作／CODEOWNERS／issue 模板指向 `Hao0321` 的 security advisory；本 fork 自有 `.github/` 與 CI |
| issue #15 | 不適用 | 上游 v0.23.0 移除 `DEFAULT_RULES` 導致 `examples/04_shorts_gate.py` 壞掉；本 fork `shorts_gate.py:118` 仍有 `DEFAULT_RULES`，範例可用 |
| issue #16 | 不適用 | `gate_shorts` 缺 `segs` 拋 `KeyError`；本 fork 實測回傳 `(False, {'ok': False, 'fails': ['SPEC segs ...']})`，缺陷不存在 |

**觸發條件**：本 fork 決定引進 Editkin 環境，或上游清除 `src/` 中的私人身分且拆出可獨立的 gate 修正時重評。

## 2026-08-31：v0.23.0 release bundle 不採用；watermark 維持

**決定**：不合併 `1ec32f4` 或 `b74b3be`，`reviewed_through` 維持 `6dc9ad8`。

**理由**：兩個 release commit 合計跨 178 個檔案，且仍把 release identity 指向 `Hao0321`，
並含私人品牌內容；直接採用會違反公開 fork 與本 fork Path 1/CapCut 契約。這是有界審查，
不是把其後 10 個 updater/release commits 視為已審。

## 2026-08-23：實查 v0.21.2（PR #13），維持不引用

**決定**：`reviewed_date` 推進到 2026-08-23，`reviewed_through` 不動。上游 `release/v0.21.2`
（`62f44e6`）逐項看完，仍不引用。

**理由（三項都實查過，不是類推）**：
1. 拒絕 v0.14–v0.21.1 的主因（共用模組帶私人識別字串）在 v0.21.2 **仍然成立**：`src/` 底下
   `Hao0321` 4 檔、`馬來西亞` 6 檔、`桃園機場` 2 檔、`IMG_5998` 1 檔，專案代號 `#000`–`#006`
   散在五個檔案。本 fork 是公開 repo 且已中性化，合併等於倒退。
2. 這一版的主題（caption `chip` 種類、`persistent_label_policy: intro`）渲染端在
   `src/caption_director.py`，**本 fork 沒有這個檔案**；`src/publish_hub.py` 同樣沒有。只搬
   `shorts_gate.py` 的 25 行會讓 gate 放行本 fork 渲染不出來的字幕。
3. 逐檔確認**沒有可獨立取用的錯誤修正**：`shorts_autopilot.py` 的 +186 行是新功能
   （editorial fingerprint，schema 名 `hao.editorial-fingerprint/v1`），其餘檔案跟著同一條線。

**觸發條件**：上游把 `src/` 的私人識別字串清乾淨，或本 fork 自行實作 `caption_director`
對應層。在那之前這一批不需要再評估。

## 2026-08-22：不合併上游 v0.14–v0.21.1 批次（11 commits）

**決定**：`fc4d818` 到 `6dc9ad8` 共 11 個上游提交標記為已審查、整批不合併，review
watermark 推進到 `6dc9ad8b3dc9b2ef158e4eac835f5f721e5b3bed`。watermark 只代表審查過，
不代表採用。

**理由**：這批是 216 個檔案、+42,129/-1,576 行的產品線重寫（visual director、3D、
tracked graphics、publish hub、code-cleanup-helper skill）。兩件事讓它不能整批合併、
也不能逐檔挑：

1. **會把個人／私人識別字串帶回公開 fork。** 上游看來是從作者的私人工作副本重新
   發布：本 fork 已中性化的共用模組又被改回去。實際命中——`Hao0321`／`hao0321` 7 次、
   專案代號 `#000`–`#006` 18 次、`馬來西亞` 7 次、`桃園機場` 2 次、`IMG_5998` 1 次，
   全在 `src/` 的共用檔案裡（`scene_audit.py`、`frame_audit.py`、`text_overlay.py` 等）。
2. **共用檔案的改動已綁在新架構上。** 例如 `effects.py` 的 `apply_cinematic_grade()`
   改成呼叫 `visual_master.lut_filter_for_plan()`；其他共用檔新增
   `art_direction`、`project_paths`、`publish_hub`、`editorial_templates` 等 import。
   要挑其中一支就得把整條上游產品線帶進來，而那正是本 fork 決定不走的方向。

另外 `src/system_health.py` 被上游改寫成單行 docstring 的精簡版，移掉了本 fork
TESTS／IMPORT_SANITY／CORE_FILES 三類分開報告與真 ffmpeg 測試集——那是本 fork 的
穩定性中樞，降級採用沒有理由。Path 1（本 fork 的產品：GUI 與可攜 EXE）上游完全沒碰。

**審查方式**（以便日後判斷這份結論的強度）：比對 baseline→`upstream/main` 的完整檔案
交集（28 個共用檔、約 2,600 行）、逐檔 numstat、共用檔的新增 import 掃描、私人識別字串
掃描，並實讀 `effects.py`、`system_health.py`、`scene_audit.py`、`frame_audit.py`、
`text_overlay.py` 的差異。未逐行讀完 2,600 行——結論是「整批因結構性理由不採用」，
不是「逐行確認每個改動都無價值」。

**後續採用門檻**：上游若把個人識別字串清出共用模組，或本 fork 決定引進 visual
master／publish hub 架構，屆時以當時的上游程式重新評估，不沿用本次結論。單獨想要的
能力（例如 word captions 時間軸、shorts gate 檢查）以本 fork 自己的實作補，不 cherry-pick。


## 2026-08-12：不直接合併上游 v0.13.0 updater／storage commits

**決定**：將上游 `fb1fc8f`、`f4527c4`、`0aeaf48` 標記為已審查但不直接合併；PR #3
維持 deferred。review watermark 推進到 `0aeaf48c19a7820741ccca3a4184b9d8bec816dc`，不表示程式已採用。

**理由**：本 fork 與上游都已發布不同內容的 `v0.13.0`；上游 updater/channel/Skill 指向
`Hao0321`，無法安全更新 `SanHsien` fork。正式上游 ZIP 又缺 `.gitignore`，manifest 私人路徑
掃描沒有命中仍存在的 BGM 私人預設。storage lifecycle 的 current-only 方向值得保留，但會修改
Shorts 成片命名，且目前 cleanup 在所有 fail-closed 驗證完成前就刪除中間檔。

**後續採用門檻**：若要移植，另做 fork 專用 release identity/版本遷移；source archive 將
`.gitignore` 設為 required；storage cleanup 改成 validate-first 並補失敗不刪檔、GUI/CLI 舊輸出
相容與 rollback 測試。逐項證據見 [`UPSTREAM.md`](UPSTREAM.md)。

## 2026-08-09：Path 1 GUI 採薄層 Tkinter + 可攜單檔 EXE

**決定**：以 `path1_core.py` 接回既有 Programmatic pipeline，`path1_gui.py` 只處理表單、
背景 thread、日誌與本機設定；Windows 版本用 PyInstaller 打成單檔 EXE，內嵌 NumPy、Pillow、
ffmpeg 與 ffprobe。OCR 保持選配，不進基礎 EXE。

**理由**：`yt_fetch` 已證明「薄層 Tkinter + 共用核心 + PyInstaller」符合使用者的 Windows
local-first 習慣。Path 1 的價值是既有可重現剪輯與 QA，不應為 GUI 重寫一份規則；影音工作若在
Tk 主執行緒同步執行又會造成介面假死。單檔 EXE 讓非 Python 使用者可直接使用，但仍須保留
ffmpeg/ffprobe 的版本與授權證據。

**限制**：GUI 的 Shorts scan 只生成 `_plan.py` 骨架，不替人編造畫面事實；交付 QA 的全幀圖
仍需人工查看。FFmpeg build 若缺授權/readme、缺 ffprobe 或含 `--enable-nonfree`，封裝直接停止。

## 2026-08-09：上游 PR #1／#2 不重複合併

**決定**：不 cherry-pick／merge 上游 PR #1 與 #2；兩者標記為已被 v0.12 後續實作
supersede，評估證據記在 [`UPSTREAM.md`](UPSTREAM.md)。

**理由**：兩個 PR 共同修的 `Path` import crash 已由現行函式內 lazy import 解決；PR #1 的
私人 keyword map 也已演進成中性的 `EXAMPLE_KEYWORD_MAP` 與 zero-config filename matching，
列出的私人 identifier 全數不存在。PR #1 對現行 upstream 已衝突，PR #2 套用後只會留下重複
global import，沒有新增行為或測試價值。

## 2026-08-09：Windows-first 是主要驗收契約

**決定**：Windows 11 + PowerShell 作為主要開發、除錯與完整驗收環境；提交前以
`tools/dev_check.ps1` 為 canonical gate。Programmatic path 仍維持 Linux/macOS 相容性，
由 Ubuntu CI 提供第二平台證據，但不能取代 Windows full health。

**理由**：本 fork 的差異集中在 CapCut Desktop、PowerShell 程序控制、CP950/UTF-8、CJK 路徑
與 Windows ffmpeg。原 CI 只在 Ubuntu 跑 full health，無法證明主要採用路徑。

## 2026-08-09：建立可追蹤的長期 fork

**決定**：fork `Hao0321/video-autopilot-kit`，保留 MIT 授權與完整歷史，以 upstream remote
持續追蹤；本 fork 聚焦可重現 Windows 開發環境、測試與採用阻塞修正。

**理由**：上游仍活躍、內容與程式工具有實用價值，但 v0.12 的文件／demo／公開 API 出現回歸，
且原 repo 缺少標準 CI、pytest 與貢獻治理骨架。直接使用會難以判斷升級是否安全。

**限制**：不把 fork 包裝成原創專案，不移除原作者標示；上游更新必須逐筆審查。

## 2026-08-09：恢復 Shorts gate 自訂校準契約

**決定**：恢復 `DEFAULT_RULES`、`merge_rules()`、`gate_shorts(spec, rules)` 與
`assert_shorts(spec, rules)`，同時保留 v0.12 的 S-R、S-P、S-Q。

**理由**：README、SETUP 與 example 04 都將 `rules=` 當公開採用契約；v0.12 移除它後，
quickstart 直接 ImportError，而且使用者無法依自己的 3–5 支影片校準。

## 2026-08-09：KIAO Voice 只列為受控人工整合

**決定**：可用非敏感短片試用其 VTT/SRT/TXT 輸出，但不 fork、不做未授權自動化，也不把它
當成 pipeline 的權威真值來源。

**理由**：目前沒有可 fork 的公開原始碼或公開 API 證據；正式隱私政策載明批次轉錄檔與逐字稿
預設保留 30 天，且可能交由第三方技術供應商處理，與首頁的簡化「不保留」說法不完全一致。

## 2026-08-09：不啟用 Dependabot 自動合併

**決定**：Dependabot 只提 PR；CI 與人工審查通過後才合併。

**理由**：本 repo 是活躍 upstream 的工具集合，選配影音/OCR 依賴與多平台行為容易受版本影響，
自動合併的收益小於回歸風險。

## 2026-08-29：上游檢查補上 PR 與 issue 兩個面向

**決定**：`check_upstream_updates.py` 補上以 `--state all` 收集上游 PR／issue 的邏輯，
`upstream-check.yml` 補 `GH_TOKEN: ${{ github.token }}`，新增 `tests/test_upstream_updates.py`。
Baseline 既有的水位不動。

**理由**：`docs/UPSTREAM.md` 早就寫著「四個面向都要看」，`upstream_baseline.json` 也記著
`reviewed_pr_through` 與 `reviewed_issue_through`——但**沒有任何程式讀那兩個欄位**，檢查器只比對
commit 水位。那兩個面向不是「查過沒發現」，是根本沒查，而每週的排程報告長得跟查過一樣綠。
這是艦隊層級的問題：24 個 fork 裡 21 個都這樣（`SanHsien/repo-fleet-ops` 的 `docs/INCIDENTS.md`
第十條）。參考實作是 `SanHsien/harness-guard`。

三個性質，缺一不可：

- **`--state all`**：只查 `open` 看不到「開了又關、沒有合併」的 PR，而那正是「上游拒收、但可能對
  本 fork 有價值」的一類——已合併的遲早會經由 commit 抵達，被關掉的永遠不會。
- **`gh` 失敗時回 `None` 不回 `[]`**，報告寫 `Not checked` 並 **fail closed**（exit 2）。
  「沒查到」和「沒有」在綠色報告裡長得一樣，只有一個是真的。
- **`GH_TOKEN`**：`gh` 在 Actions 裡沒有憑證就列舉不到，配上 fail closed 會讓紅燈的意思變成
  「檢查器壞了」而不是「上游有東西」。

**證據**：落地後實跑 `python tools/check_upstream_updates.py`，三個面向都印出水位與待辦數；
本 repo 的 gate 全綠。

**已知代價**：水位以上真的有東西時，每週的 upstream-check 會回 exit 1。那是它該做的事——先前的
綠燈不是「沒有待辦」，是沒有人看。

**觸發條件**：報告列出項目時逐筆讀 diff、把採用／略過理由寫進本檔，然後才推進 baseline 的水位。


## 2026-08-30：上游 21 個 commit 的分類審視（未推進 commit 水位）

先前對這個 repo 的常設略過理由是「共用模組仍帶私人識別字串，本 fork 是公開 repo」，
觸發條件寫的是「上游清乾淨」。本輪實查該條件與 21 個新 commit。

### 觸發條件：仍未成立，但範圍已縮小

上游 tip 仍帶 `Hao0321`（11 檔）與「馬來西亞」（2 檔）。**但落在 `src/` 的只剩三個檔案**，
而且**本 fork 一個都沒有**：

| 上游檔案 | 本 fork |
| --- | --- |
| `src/release_manager.py` | 無 |
| `src/silent_vlog_maker/checklists.py` | 無（上游在 `6cf5681` 新增） |
| `src/silent_vlog_maker/routing.py` | 無（同上） |

其餘命中在 `LICENSE`／`README`／`examples/README.md` 等**作者署名**處——那是應該留著的，
不是外洩。所以「私人識別字串」已經不再是擋住整批引用的理由，真正擋住的是下面那條。

### 不引用：Editkin v4 轉向（`6cf5681`、`23f87b6`、`59bb9f7` 及其後續）

`6cf5681` **整個刪掉 `src/capcut_helpers/`**（−3549 行，19 個檔案，本 fork 有 2 份測試覆蓋），
把唯一的剪輯執行路徑換成 Editkin v4。上游 `SETUP.md` 自己寫：「這個 kit 只有一條現行剪輯執行
路徑：**Editkin v4 structured workflow**」「使用 Editkin 支援的 **client/server 環境**」。

也就是說引用它等於：刪掉本 fork 現在能跑的 CapCut 工具鏈，換成一個**需要外部 client/server
環境**、而本 fork 沒有也不打包的執行期。這不是「產品方向不同」這種空話——是本線引用之後會失去
可執行能力、且換不到可執行的替代品。

**觸發條件**：本 fork 決定引進 Editkin 環境，或上游恢復第二套 editor runtime。

### 不引用：發佈中樞與 release 打包（`62f44e6`／`0f9c367`／`9252d89`／`1c660a8` 等）

這些改的是上游的發佈側：`publish_hub.py`、`autonomy_standard`、`remix_planner`、
`release_manager.py`。**本 fork 一個都沒有**（`git ls-files | grep -E "publish_hub|autonomy_standard|remix_planner"` 0 命中）。
例如 `0f9c367`「prevent withdrawn renders from resurfacing」全在 `src/publish_hub.py`。

與本 fork 重疊的部分只有 `.github/workflows/ci.yml`、`README*`、`SETUP*`、`CHANGELOG.md`
——**這四類本 fork 都有自己的版本**（Windows/Ubuntu CI、fork 文件），上游的改動不適用。

### 不引用：`4f46728` 的 `platform_compat.py`

看起來像跨平台修正，實際只動 `_mac_font_candidates()`：調整 macOS 的 PingFang／Hiragino／
STHeiti 探測順序。本 fork 是 **Windows-first**，這段在 Windows 路徑上不會執行。

### 不引用：`cf60b58`／`23f87b6` 的 `system_health.py`

兩筆都只是往 `REQUIRED` 檔案清單追加項目，追加的全是上游才有的模組
（`workflow_contract.py`、`publish_hub.py`、`tools/code-cleanup-helper/`、
`battle_plan_components.py`）。引用會讓本 fork 的健康檢查去要求一批這裡不存在的檔案，
把一個好用的檢查變成永遠紅燈。

### 仍待審：`1ec32f4`（13 個 fork 檔）與 `b74b3be`（43 個 fork 檔）

v0.23.0 的兩個 release commit 動到本 fork 也有的產品檔（`shorts_gate.py`、`shorts_autopilot.py`、
`silent_vlog_maker/` 多個模組、`longform_maker/word_captions.py`）。**這兩筆的 diff 還沒逐行讀**，
所以 **commit 水位不推進**——推進等於宣稱審過，而事實不是。

PR 水位 13 → 14（`#14` 是 v0.23.0 的 release PR，內容即上述 commit，結論同上）；
issue 水位維持 0（實查上游 issue 數為 0）。

**下一步**：只讀 `1ec32f4` 與 `b74b3be` 對那 13／43 個檔的 diff，判斷哪些是與 Editkin 無關的
獨立修正（那些可以引用），哪些是轉向的一部分（跟著上面的結論走）。做完才推進 commit 水位。

## 2026-12-25：上游 v0.29.0 退役版（PR #41）不採用

- 上游在 2026-11-19 停止維護 Video Autopilot，改推 Editkin 桌面 app。v0.29.0（`f6d8eae`、`a72cff0`、`79a9bfa`、`d477998`）刪掉所有 Python、知識庫、範本與文件，只留退役說明，而且舊安裝用上游的更新程式更新時會自動移除程式檔。
- 本 fork 不採用，繼續維護目前的程式。這裡沒有引入上游的更新程式（`install_or_upgrade.py`、`release_manager.py`），所以不會被自動退役。之後也不要引入。
- 上游之後不會再有可用的修正，本 repo 的修正都由自己負責。上游檢查保留，用來發現上游恢復維護或變更授權。

水位：commit `d4779985c22b86368cdacb9b22407b71e9428b34`；PR `#41`；issue `#38`。

## 2026-12-26：CI 只在 Windows 跑

維護者只使用 Windows（2026-12-22 決定不維護 macOS 與 Linux）。Ubuntu 的 Python 3.9 測試改在 Windows 跑（編譯、Ruff、單元測試、system health）；3.14 仍跑完整閘門與 EXE 建置。

**重審條件**：要在 Linux 或 macOS 上實際使用時。

## 2026-12-29：新增螢幕錄影隱私掃描

- **缺口**：`screen_clean` 只切頭尾與邊緣，畫面中央的金鑰、證號只能靠人逐格看。
- **做法**：每 0.5 秒取一格，去掉沒變的畫面，用 Windows 內建 OCR 讀字，再套用 `SanHsien/agent-safety-checks` 的規則。規則不複製進來，找不到就回結束碼 2。
- **出處**：先去相近畫格再做 OCR 的順序參考 [auto-edit-workspace](https://github.com/dean9703111/auto-edit-workspace)（林鼎淵，程式碼 MIT）。它的內建辨識用 macOS Vision、Windows 預設略過；這裡為 Windows 重新撰寫，沒有複製程式碼。感謝作者。
- **不做**：不自動模糊命中區域（OCR 位置不夠準，糊錯會給人已處理的錯覺）；不接進 Path 1 EXE（規則檔在另一個 repo，EXE 拿不到）。
- **限制**：小字、低對比、出現不到 0.5 秒的內容會漏，沒命中不代表乾淨。

## 2026-12-30：減少不必要的 Actions 執行

維護者有其他 repo 因為推送時執行太多流程而被 GitHub 停用 Actions。本 repo 改為：只改維護紀錄的推送不跑 CI，只改文件的推送不跑 CodeQL。PR、排程與手動執行不變，所以必過檢查不受影響。維護紀錄的連結由推送前的本機檢查把關。

**重審條件**：文件類修改弄壞檢查卻沒被發現時。
