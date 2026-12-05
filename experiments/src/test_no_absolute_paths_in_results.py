"""No tracked Phase 2 result holds an absolute local path.

Sprint 36 D6 (team lead, 2026-12-02, option 2): F218's runner wrote each
row's `stored` field as an absolute local Windows path. The repository is
public, so a push would have published the local folder layout in a
result for good. The commit was rebuilt before the first push with the
paths relative to `experiments/phase2/results/`, and this guard has no
allowance: every tracked text file in that folder is scanned.

A path counts as absolute local when it starts with a drive letter and a
separator (`D:\\`, `D:\\\\` as escaped in JSON, or `D:/`), or with
`/home/<name>` or `/Users/<name>`. URLs, clock times and relative paths
are not matched (`test_the_scan_sees_each_form`).

Phase 1 evidence in `experiments/results/` is immutable and out of scope;
its launcher log holds such paths, which is what proves the folder scan
can fail.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

SELF = Path(__file__).resolve()
ROOT = SELF.parents[2]
THIS = SELF.relative_to(ROOT).as_posix()
SCANNED = "experiments/phase2/results"
TEXT = (".json", ".log", ".md", ".txt", ".csv")
ABSOLUTE = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:(?:\\{1,2}|/)[A-Za-z0-9._-]"
                      r"|(?<![A-Za-z0-9.])/(?:home|Users)/[A-Za-z0-9._-]")


def absolute_paths(text: str) -> list[str]:
    """Each line holding an absolute local path, cut to 120 characters."""
    return [line.strip()[:120] for line in text.splitlines()
            if ABSOLUTE.search(line)]


def tracked(folder: str = SCANNED) -> list[Path]:
    out = subprocess.run(["git", "ls-files", folder], cwd=ROOT, check=True,
                         capture_output=True, text=True).stdout.split()
    return [ROOT / p for p in out if p.endswith(TEXT)]


def test_no_result_holds_an_absolute_local_path():
    files = tracked()
    assert files, f"no tracked text files under {SCANNED}; the scan is vacuous"
    found = {p.relative_to(ROOT).as_posix(): hits
             for p in files
             if (hits := absolute_paths(p.read_text(encoding="utf-8",
                                                    errors="replace")))}
    assert not found, (
        "a result holds an absolute local path; write it relative to "
        f"{SCANNED} (Sprint 36 D6): {found}")


def test_the_scan_sees_each_form():
    for hit in ('"stored": "D:\\\\Data\\\\x\\\\f.json"',
                r"D:\Data\x\f.log",
                "C:/Users/someone/f.json",
                "E:/data/f.json",
                "/home/someone/f.json",
                "/Users/someone/f.json"):
        assert absolute_paths(hit), hit
    for miss in ('"stored": "device_samples/f218_42_mid.json"',
                 "https://api.qci-prod.com/jobs",
                 "2026-12-02T04:43:48.947282+00:00",
                 "ratio 1:2 and 10:1",
                 "experiments/phase2/results/f218_device.json"):
        assert not absolute_paths(miss), miss


def _proof(old, new, node, label):
    from injection import Mutation, assert_can_fail, run_pytest
    assert_can_fail([Mutation(SELF, old, new, expect_occurrences=1)],
                    lambda: run_pytest(f"{THIS}::{node}", ROOT), label)


def test_each_check_can_fail():
    # Each target starts with the newline only the source line has, so the
    # text of these calls never matches it.
    _proof('\nSCANNED = "experiments/phase2/results"\n',
           '\nSCANNED = "experiments/results/call_logs"\n',
           "test_no_result_holds_an_absolute_local_path",
           "a folder that holds absolute paths (Phase 1's launcher log)")
    _proof('\nABSOLUTE = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:(?:\\\\{1,2}|/)',
           '\nABSOLUTE = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:(?:#|/)',
           "test_the_scan_sees_each_form",
           "a drive path with a backslash not matched")
    _proof('\n                      r"|(?<![A-Za-z0-9.])/(?:home|Users)/',
           '\n                      r"|(?<![A-Za-z0-9.])/(?:nohome)/',
           "test_the_scan_sees_each_form",
           "a POSIX home path not matched")
