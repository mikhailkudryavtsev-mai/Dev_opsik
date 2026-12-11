import os
import subprocess
import sys
import tempfile
from pathlib import Path


def probe(cmd, cwd, timeout=2):
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return "timeout", ""
    if result.returncode == 0:
        return "ok", result.stdout.strip()
    return "error", result.stderr.strip() or f"код {result.returncode}"


if __name__ == "__main__":
    py = [sys.executable, "-c"]
    with tempfile.TemporaryDirectory() as base:
        frame = os.path.join(base, "frame")
        other = os.path.join(base, "other")
        os.mkdir(frame)
        os.mkdir(other)
        before = Path.cwd()

        cmd = py + ["from pathlib import Path; print(Path.cwd().name)"]
        assert probe(cmd, frame) == ("ok", "frame")
        assert probe(cmd, other) == ("ok", "other")
        assert probe(py + ["raise SystemExit(7)"], frame) == ("error", "код 7")
        err = "import sys; sys.stderr.write('плохо\\n'); sys.exit(1)"
        assert probe(py + [err], frame) == ("error", "плохо")
        assert probe(py + ["import time; time.sleep(10)"], frame, timeout=0.3) == ("timeout", "")
        assert probe(py + ["pass"], frame) == ("ok", "")
        assert Path.cwd() == before

        try:
            probe(["no-such-program-xyz"], frame)
        except FileNotFoundError:
            pass
        else:
            raise AssertionError
