# -*- coding: utf-8 -*-
"""longform_maker/screen_privacy_scan.py — find secrets and IDs left inside a screen recording.

`screen_clean.py` removes the head, the tail and the edges. It cannot see a key, an ID number or a
medical page in the middle of the picture. This scan reads the text in the frames and reports the
time of each hit, so the person cutting the video knows where to look.

    video -> one frame every 0.5 s -> drop frames that did not change -> OCR -> privacy rules

- OCR is the engine built into Windows (`Windows.Media.Ocr`): nothing to install, nothing uploaded.
- The rules are not copied here. They come from `tools/screen_privacy.py` of
  https://github.com/SanHsien/agent-safety-checks : pass `--privacy-tool`, set `SCREEN_PRIVACY_TOOL`,
  or keep that repo next to this one.
- The report has times and categories only, never the text that was found. Frames are kept in a
  temporary folder and deleted at the end.
- OCR misses text: small print, low contrast, anything shown for less than one step. A clean result
  does not replace the full-frame review in `capcut_helpers/delivery_qa.py`.

Exit code: 0 nothing found, 1 something found, 2 the scan is not complete (never treat 2 as clean).

    python screen_privacy_scan.py recording.mp4 [--step 0.5] [--privacy-tool PATH] [--json]

The order "drop near-identical frames first, then OCR what is left" follows auto-edit-workspace by
林鼎淵 (https://github.com/dean9703111/auto-edit-workspace, code MIT). Its reader needs macOS Vision
and skips Windows; this file is written from scratch for Windows.
"""
import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

TOOL_ENV = "SCREEN_PRIVACY_TOOL"
TOOL_NAME = Path("agent-safety-checks") / "tools" / "screen_privacy.py"
NEEDED = ("inspect_ocr_text", "scan_secrets", "drop_image_pii_hits", "keyword_hits", "redact_text")
OCR_TIMEOUT_PER_FRAME = 5.0

# Read from stdin, so no execution policy has to be changed. One JSON line per frame.
_OCR_PS = r"""
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding $false
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics, ContentType = WindowsRuntime]
$asTask = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' } | Select-Object -First 1
function Wait-Op($op, $type) { $task = $asTask.MakeGenericMethod($type).Invoke($null, @($op)); $null = $task.Wait(-1); $task.Result }
$engine = [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages()
if ($null -eq $engine) { throw 'no OCR language installed' }
Get-ChildItem -LiteralPath $env:SCREEN_SCAN_FRAMES -Filter *.png | Sort-Object Name | ForEach-Object { $file = Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync($_.FullName)) ([Windows.Storage.StorageFile]); $stream = Wait-Op ($file.OpenAsync([Windows.Storage.FileAccessMode]::Read)) ([Windows.Storage.Streams.IRandomAccessStream]); $decoder = Wait-Op ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($stream)) ([Windows.Graphics.Imaging.BitmapDecoder]); $bitmap = Wait-Op ($decoder.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap]); $result = Wait-Op ($engine.RecognizeAsync($bitmap)) ([Windows.Media.Ocr.OcrResult]); $stream.Dispose(); $lines = @($result.Lines | ForEach-Object { $_.Text }); @{ frame = $_.Name; lines = $lines } | ConvertTo-Json -Compress }
"""


class ScanIncomplete(RuntimeError):
    """The scan could not look at everything; the caller must not read this as clean."""


def find_rules(explicit=None):
    """Path of screen_privacy.py: argument, then environment, then a sibling checkout."""
    given = explicit or os.environ.get(TOOL_ENV)
    if given:
        path = Path(given)
        if not path.is_file():
            raise ScanIncomplete(f"privacy rules not found: {path}")
        return path
    for parent in Path(__file__).resolve().parents:
        if (parent / TOOL_NAME).is_file():
            return parent / TOOL_NAME
    raise ScanIncomplete(f"privacy rules not found; pass --privacy-tool or set {TOOL_ENV}")


def load_rules(path):
    spec = importlib.util.spec_from_file_location("_screen_privacy_rules", str(path))
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except Exception as exc:  # noqa: BLE001 - whatever is wrong with the file, the scan cannot run
        raise ScanIncomplete(f"privacy rules cannot be loaded: {type(exc).__name__}") from exc
    missing = [name for name in NEEDED if not callable(getattr(module, name, None))]
    if missing:
        raise ScanIncomplete(f"privacy rules lack {', '.join(missing)}")
    return module


def extract_frames(video, folder, step):
    """Write the frames worth reading as PNG. Returns [(file name, seconds)]."""
    # mpdecimate compares with the last frame it kept, so a slow change is not lost bit by bit,
    # and one changed 8x8 block (a small popup) is enough to keep a frame.
    out = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-map", "0:v:0", "-vf",
         f"fps={1 / step:.6f},mpdecimate,showinfo", "-fps_mode", "vfr", "-an",
         os.path.join(str(folder), "f_%06d.png")],
        capture_output=True, encoding="utf-8", errors="replace")
    names = sorted(p.name for p in Path(folder).glob("f_*.png"))
    times = [float(t) for t in re.findall(r"showinfo.*?\bpts_time:\s*([0-9.]+)", out.stderr or "")]
    if out.returncode != 0 or not names:
        raise ScanIncomplete("ffmpeg could not read frames from the video")
    if len(times) != len(names):
        raise ScanIncomplete(f"{len(names)} frames but {len(times)} time stamps")
    return list(zip(names, times))


def windows_ocr(folder, count):
    """OCR every PNG in `folder`. Returns {file name: text}."""
    if sys.platform != "win32":
        raise ScanIncomplete("built-in OCR needs Windows")
    shell = os.path.join(os.environ.get("SystemRoot", r"C:\Windows"),
                         "System32", "WindowsPowerShell", "v1.0", "powershell.exe")
    try:
        out = subprocess.run(
            [shell, "-NoLogo", "-NoProfile", "-NonInteractive", "-Command", "-"],
            input=_OCR_PS, capture_output=True, encoding="utf-8", errors="replace",
            env={**os.environ, "SCREEN_SCAN_FRAMES": str(folder)}, timeout=60 + OCR_TIMEOUT_PER_FRAME * count)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ScanIncomplete(f"OCR did not finish: {type(exc).__name__}") from exc
    texts = {}
    for line in (out.stdout or "").splitlines():
        if line.startswith("{"):
            row = json.loads(line)
            texts[row["frame"]] = "\n".join(row["lines"] or [])
    return texts


def classify(rules, text):
    """(categories that must not be published, categories to look at)."""
    must = list(rules.scan_secrets(text)) + list(rules.drop_image_pii_hits(text))
    if rules.inspect_ocr_text(text)[0] and not must:
        # Newer rules also catch keys the OCR misread (AKIA read as AKlA).
        slips = list(rules.ocr_slip_hits(text)) if hasattr(rules, "ocr_slip_hits") else []
        must = slips or ["敏感關鍵字：" + "、".join(rules.keyword_hits(text))]
    look = [] if must or rules.redact_text(text) == text else ["電話、Email 等可遮蔽的個資"]
    return sorted(set(must)), look


def scan(video, step=0.5, privacy_tool=None, ocr=windows_ocr):
    """Scan one recording. Raises ScanIncomplete when any part could not be checked."""
    if not 0.05 <= step <= 5:   # also rejects NaN
        raise ValueError(f"step={step} must be between 0.05 and 5 seconds")
    if not Path(video).is_file():
        raise ScanIncomplete(f"video not found: {video}")
    rules = load_rules(find_rules(privacy_tool))
    with tempfile.TemporaryDirectory(prefix="screen-privacy-") as folder:
        frames = extract_frames(video, folder, step)
        texts = ocr(folder, len(frames))
    unread = [name for name, _ in frames if name not in texts]
    if unread:
        raise ScanIncomplete(f"OCR returned nothing for {len(unread)} of {len(frames)} frames")
    if not any(t.strip() for t in texts.values()):
        raise ScanIncomplete("OCR found no text at all; a screen recording should have some")
    hits, review = [], []
    for name, seconds in frames:
        must, look = classify(rules, texts[name])
        if must:
            hits.append({"seconds": round(seconds, 2), "found": must})
        elif look:
            review.append({"seconds": round(seconds, 2), "found": look})
    return {"frames_read": len(frames), "step": step, "hits": hits, "review": review}


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001 - a replaced stream has no reconfigure
            pass
    parser = argparse.ArgumentParser(description="掃描螢幕錄影裡的金鑰、證號與敏感頁面。結束碼：0 沒找到、1 找到、2 沒掃完。")
    parser.add_argument("video")
    parser.add_argument("--step", type=float, default=0.5, help="每幾秒取一格（預設 0.5）")
    parser.add_argument("--privacy-tool", help="agent-safety-checks 的 tools/screen_privacy.py 路徑")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        report = scan(args.video, args.step, args.privacy_tool)
    except (ScanIncomplete, ValueError) as exc:
        print(f"[INCOMPLETE] {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for tag, rows in (("HIT", report["hits"]), ("REVIEW", report["review"])):
            for row in rows:
                print(f"[{tag}] {row['seconds']:.2f} 秒：{'、'.join(row['found'])}")
        print(f"讀了 {report['frames_read']} 格（只讀畫面有變的），命中 {len(report['hits'])}、建議看 {len(report['review'])}。"
              "文字辨識會漏字，沒命中仍要逐格看過成片。")
    return 1 if report["hits"] else 0


if __name__ == "__main__":
    sys.exit(main())
