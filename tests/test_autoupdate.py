"""Tests for regix.autoupdate notice gating."""

from __future__ import annotations

import json
import time
from pathlib import Path
from unittest.mock import patch

from regix import autoupdate


class _FakeStream:
    def __init__(self, *, is_tty: bool) -> None:
        self._is_tty = is_tty
        self.chunks: list[str] = []

    def isatty(self) -> bool:
        return self._is_tty

    def write(self, text: str) -> int:
        self.chunks.append(text)
        return len(text)

    def flush(self) -> None:
        pass


def _prepare_cache(tmp_path: Path, latest: str = "9.9.9") -> None:
    cache_file = tmp_path / "update_check.json"
    cache_file.write_text(
        json.dumps({"last_check": time.time(), "latest_version": latest}),
        encoding="utf-8",
    )


def test_update_notice_suppressed_when_stderr_not_tty(tmp_path: Path, monkeypatch) -> None:
    _prepare_cache(tmp_path)
    monkeypatch.delenv("CI", raising=False)
    monkeypatch.delenv("NO_AUTOUPDATE", raising=False)
    monkeypatch.delenv("AUTO_UPGRADE", raising=False)
    monkeypatch.delenv("REGIX_AUTO_UPGRADE", raising=False)
    stream = _FakeStream(is_tty=False)
    with (
        patch.object(autoupdate, "_get_cache_dir", return_value=tmp_path),
        patch.object(autoupdate.metadata, "version", return_value="0.1.0"),
        patch.object(autoupdate, "_spawn_detached_check") as spawn,
        patch.object(autoupdate.sys, "stderr", stream),
    ):
        autoupdate.check_for_updates("regix")
    assert stream.chunks == []
    spawn.assert_not_called()


def test_update_notice_emitted_when_stderr_is_tty(tmp_path: Path, monkeypatch) -> None:
    _prepare_cache(tmp_path)
    monkeypatch.delenv("CI", raising=False)
    monkeypatch.delenv("NO_AUTOUPDATE", raising=False)
    monkeypatch.delenv("AUTO_UPGRADE", raising=False)
    monkeypatch.delenv("REGIX_AUTO_UPGRADE", raising=False)
    stream = _FakeStream(is_tty=True)
    with (
        patch.object(autoupdate, "_get_cache_dir", return_value=tmp_path),
        patch.object(autoupdate.metadata, "version", return_value="0.1.0"),
        patch.object(autoupdate, "_spawn_detached_check") as spawn,
        patch.object(autoupdate.sys, "stderr", stream),
    ):
        autoupdate.check_for_updates("regix")
    output = "".join(stream.chunks)
    assert "0.1.0 → 9.9.9" in output
    spawn.assert_not_called()
