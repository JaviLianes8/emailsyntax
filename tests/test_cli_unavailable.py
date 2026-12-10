"""Input and output descriptor failures remain distinct from an early pipe close."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

from emailsyntax._cli import main


def _env() -> dict[str, str]:
    return dict(os.environ, PYTHONPATH=str(Path(__file__).resolve().parents[1] / "src"))


@pytest.mark.skipif(not Path("/dev/full").exists(), reason="requires a real full device")
@pytest.mark.parametrize("args", [["--help"], ["--version"], ["test@example.org"], ["--json", "x"]])
@pytest.mark.parametrize("flags", [[], ["-u"]])
def test_full_device_reports_one_write_error(args: list[str], flags: list[str]) -> None:
    with Path("/dev/full").open("wb") as stream:
        result = subprocess.run(
            [sys.executable, *flags, "-m", "emailsyntax", *args],
            stdout=stream,
            stderr=subprocess.PIPE,
            env=_env(),
            timeout=30,
        )
    assert result.returncode == 1
    assert result.stderr.splitlines() == [b"error: cannot write to stdout"]


@pytest.mark.skipif(os.name != "posix", reason="requires POSIX descriptor redirection")
@pytest.mark.parametrize("flags", [[], ["-u"]])
def test_missing_input_descriptor_reports_one_read_error(flags: list[str]) -> None:
    result = subprocess.run(
        ["sh", "-c", 'exec "$@" <&-', "sh", sys.executable, *flags, "-m", "emailsyntax", "--stdin"],
        capture_output=True,
        env=_env(),
        timeout=30,
    )
    assert result.returncode == 1 and not result.stdout
    assert result.stderr.splitlines() == [b"error: cannot read from stdin"]


def test_unavailable_stdin_has_fixed_diagnostic(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setattr(sys, "stdin", None)
    assert main(["--stdin", "--json"]) == 1
    output = capsys.readouterr()
    assert output.out == "" and output.err == "error: cannot read from stdin\n"


def test_main_leaves_callers_pipe_descriptor_alone(monkeypatch: pytest.MonkeyPatch) -> None:
    reader, writer = os.pipe()
    os.close(reader)
    with os.fdopen(writer, "wb", buffering=0) as raw:

        class Output:
            encoding = "utf-8"

            def write(self, text: str) -> int:
                return raw.write(text.encode("utf-8"))

            def fileno(self) -> int:
                return raw.fileno()

        before = os.fstat(writer)
        monkeypatch.setattr(sys, "stdout", Output())
        assert main(["test@example.org"]) == 1
        assert os.path.samestat(before, os.fstat(writer))
        with pytest.raises(OSError):
            os.write(writer, b"x")


@pytest.mark.parametrize("args", [["--help"], ["--version"], ["test@example.org"], ["--json", "x"]])
def test_unavailable_stdout_has_fixed_diagnostic(
    args: list[str],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    with monkeypatch.context() as patch:
        patch.setattr(sys, "stdout", None)
        assert main(args) == 1
    output = capsys.readouterr()
    assert output.out == ""
    assert output.err == "error: cannot write to stdout\n"
