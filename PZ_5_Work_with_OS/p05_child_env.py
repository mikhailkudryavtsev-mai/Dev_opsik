import os


def child_env(label):
    label = label.strip()
    if not label:
        raise ValueError("пустая метка")
    env = os.environ.copy()
    env["FRAME_JOB"] = label
    env.pop("FRAME_DRAFT", None)
    return env


if __name__ == "__main__":
    from unittest import mock

    with mock.patch.dict(os.environ, {"FRAME_DRAFT": "1", "KEEP_ME": "yes"}):
        env = child_env(" night ")
        assert env["FRAME_JOB"] == "night"
        assert "FRAME_DRAFT" not in env
        assert env["KEEP_ME"] == "yes"
        assert os.environ["FRAME_DRAFT"] == "1"
        assert "FRAME_JOB" not in os.environ

        first, second = child_env("a"), child_env("b")
        assert first is not second
        first["FRAME_JOB"] = "changed"
        assert second["FRAME_JOB"] == "b"
        assert child_env("c")["FRAME_JOB"] == "c"

        for bad in ["", "   ", "\t\n"]:
            try:
                child_env(bad)
            except ValueError:
                pass
            else:
                raise AssertionError(bad)
