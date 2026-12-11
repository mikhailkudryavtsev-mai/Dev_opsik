import subprocess
import sys
from unittest import mock

FAST = "print(42)"
BROKEN = "raise SystemExit(7)"
SLEEPY = "import time; time.sleep(30)"


def run_robot(code, timeout):
    command = [sys.executable, "-c", code]
    with subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    ) as proc:
        try:
            out, err = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.communicate()
            raise
        if proc.returncode != 0:
            raise subprocess.CalledProcessError(
                proc.returncode, command, output=out, stderr=err
            )
        return out


if __name__ == "__main__":
    created = []
    real_popen = subprocess.Popen

    def spy(*args, **kwargs):
        proc = real_popen(*args, **kwargs)
        created.append(proc)
        return proc

    with mock.patch("subprocess.Popen", spy):
        assert run_robot(FAST, timeout=3) == "42\n"

        try:
            run_robot(BROKEN, timeout=3)
        except subprocess.CalledProcessError as error:
            assert error.returncode == 7
            assert error.cmd[-1] == BROKEN
        else:
            raise AssertionError

        try:
            run_robot(SLEEPY, timeout=0.2)
        except subprocess.TimeoutExpired:
            pass
        else:
            raise AssertionError

        assert run_robot("pass", timeout=3) == ""

        try:
            run_robot("import sys; sys.stderr.write('oops'); sys.exit(2)", timeout=3)
        except subprocess.CalledProcessError as error:
            assert error.stderr == "oops"
            assert error.returncode == 2

        big = run_robot('print("x" * 100000)', timeout=5)
        assert len(big) == 100001

    for proc in created:
        assert proc.poll() is not None
        assert proc.stdout.closed and proc.stderr.closed
