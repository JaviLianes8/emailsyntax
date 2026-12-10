"""A downstream program may exit before reading a single byte."""

from __future__ import annotations

import errno
import io
import os
import subprocess
import sys
from pathlib import Path

import pytest

from emailsyntax._cli import main


@pytest.mark.parametrize("args", [["--help"], ["--version"], ["test@example.org"], ["--json", "x"]])
@pytest.mark.parametrize("unbuffered", [False, True])
def test_closed_reader_exits_quietly(args: list[str], unbuffered: bool) -> None:
    env = dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[1] / "src"))
    env.pop("PYTHONUNBUFFERED", None)
    if unbuffered:
        env["PYTHONUNBUFFERED"] = "1"
    reader, writer = os.pipe()
    os.close(reader)
    with os.fdopen(writer, "wb") as stream:
        result = subprocess.run(
            [sys.executable, "-m", "emailsyntax", *args],
            stdout=stream,
            stderr=subprocess.PIPE,
            env=env,
            timeout=30,
        )
    assert (result.returncode, result.stderr) == (1, b"")


@pytest.mark.parametrize("code", [errno.EINVAL, errno.ENOSPC])
def test_output_errors_other_than_a_closed_pipe_propagate(
    code: int,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class BadFile(io.StringIO):
        def write(self, text: str) -> int:
            raise OSError(code, "output failed")

    monkeypatch.setattr(sys, "stdout", BadFile())
    with pytest.raises(OSError) as exc:
        main(["test@example.org"])
    assert exc.value.errno == code


def test_stderr_failure_is_not_a_closed_stdout(monkeypatch: pytest.MonkeyPatch) -> None:
    class BadFile(io.StringIO):
        def write(self, text: str) -> int:
            raise BrokenPipeError

    monkeypatch.setattr(sys, "stderr", BadFile())
    with pytest.raises(BrokenPipeError):
        main([])
