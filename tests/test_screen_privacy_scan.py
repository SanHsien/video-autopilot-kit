"""screen_privacy_scan: real ffmpeg frames with a stand-in OCR, plus one real Windows OCR run."""
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "longform_maker"))

import screen_privacy_scan as sps  # noqa: E402

RULES = '''
def scan_secrets(text): return ["KEY"] if "SECRETKEY" in text else []
def drop_image_pii_hits(text): return ["ID"] if "IDNUMBER" in text else []
def keyword_hits(text): return ["診斷"] if "診斷" in text else []
def ocr_slip_hits(text): return ("KEY",) if "MISREAD" in text else ()
CHECKS = (scan_secrets, drop_image_pii_hits, keyword_hits, ocr_slip_hits)
def inspect_ocr_text(text): return (any(check(text) for check in CHECKS), "")
def redact_text(text): return text.replace("PHONE", "[phone]")
'''
needs_ffmpeg = pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg not installed")


@pytest.fixture
def rules(tmp_path):
    path = tmp_path / "rules.py"
    path.write_text(RULES, encoding="utf-8")
    return path


@pytest.fixture
def video(tmp_path):
    """Black 2 s, white 1 s, black 2 s: three different pictures at 0, 2 and 3 seconds."""
    path = tmp_path / "rec.mp4"
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=black:s=320x180:r=30:d=5",
         "-vf", "drawbox=c=white:t=fill:enable='between(t,2,2.99)'", "-pix_fmt", "yuv420p",
         str(path)], check=True)
    return path


def reader(*texts):
    def ocr(folder, count):
        names = sorted(p.name for p in Path(folder).glob("*.png"))
        return dict(zip(names, texts))
    return ocr


@needs_ffmpeg
def test_reports_time_and_category_but_never_the_text(video, rules):
    report = sps.scan(video, privacy_tool=rules, ocr=reader("hello", "SECRETKEY IDNUMBER", "PHONE"))
    assert report["frames_read"] == 3
    assert report["hits"] == [{"seconds": 2.0, "found": ["ID", "KEY"]}]
    assert [r["seconds"] for r in report["review"]] == [3.0]
    assert "SECRETKEY" not in json.dumps(report)


@needs_ffmpeg
def test_keyword_pages_and_misread_keys_are_hits(video, rules):
    report = sps.scan(video, privacy_tool=rules, ocr=reader("診斷", "MISREAD", "ok"))
    assert [h["found"] for h in report["hits"]] == [["敏感關鍵字：診斷"], ["KEY"]]


@needs_ffmpeg
@pytest.mark.parametrize("ocr", [reader("only", "two"), reader("", " ", ""), reader()])
def test_missing_or_empty_ocr_is_incomplete(video, rules, ocr):
    with pytest.raises(sps.ScanIncomplete):
        sps.scan(video, privacy_tool=rules, ocr=ocr)


@needs_ffmpeg
def test_cli_exit_codes(video, rules, tmp_path, monkeypatch, capsys):
    args = [str(video), "--privacy-tool", str(rules)]
    for texts, code in ((("a", "b", "c"), 0), (("a", "SECRETKEY", "c"), 1), (("a",), 2)):
        monkeypatch.setattr(sps.scan, "__defaults__", (0.5, None, reader(*texts)))
        assert sps.main(args) == code
        assert "SECRETKEY" not in "".join(capsys.readouterr())
    broken = tmp_path / "broken.mp4"
    broken.write_bytes(b"not a video")
    assert sps.main([str(broken), "--privacy-tool", str(rules)]) == 2


def test_unusable_rules_or_input_are_incomplete(tmp_path, rules, monkeypatch):
    clip = tmp_path / "x.mp4"
    clip.write_bytes(b"x")
    (tmp_path / "syntax.py").write_text("def (", encoding="utf-8")
    (tmp_path / "partial.py").write_text("def scan_secrets(t): return []", encoding="utf-8")
    for tool in ("syntax.py", "partial.py", "missing.py"):
        with pytest.raises(sps.ScanIncomplete):
            sps.scan(clip, privacy_tool=tmp_path / tool)
    with pytest.raises(sps.ScanIncomplete):
        sps.scan(tmp_path / "none.mp4", privacy_tool=rules)
    monkeypatch.setenv(sps.TOOL_ENV, str(rules))
    assert sps.find_rules() == rules


@pytest.mark.parametrize("step", [0, -1, 6, math.nan, math.inf])
def test_bad_step_is_rejected(tmp_path, rules, step):
    with pytest.raises(ValueError):
        sps.scan(tmp_path / "x.mp4", step=step, privacy_tool=rules)


@pytest.mark.skipif(sys.platform != "win32", reason="Windows OCR")
def test_the_real_windows_ocr_reads_a_frame(tmp_path):
    from PIL import Image, ImageDraw, ImageFont
    image = Image.new("RGB", (800, 200), "white")
    font = ImageFont.load_default(48)
    ImageDraw.Draw(image).text((40, 60), "Invoice 20261229", font=font, fill="black")
    image.save(tmp_path / "f_000001.png")
    texts = sps.windows_ocr(tmp_path, 1)
    if not texts:
        pytest.skip("no OCR language installed on this machine")
    assert "20261229" in texts["f_000001.png"]
